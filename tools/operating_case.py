"""Bounded annual FCFF illustration. Optional year_end_convention: month_end or anniversary.
Defaults to month_end when as_of is a month end, otherwise anniversary.
Read JSON from stdin, write JSON to stdout.
"""
import json
import math
import sys
from calendar import monthrange
from datetime import date

FIELDS = {"method", "discount_basis", "as_of", "units", "years", "wacc",
          "stable_growth", "incremental_roic"}
OPTIONAL = {"surplus_cash", "funded_debt", "offered_operating_ev", "year_end_convention"}
YEAR_FIELDS = {"end", "ebit", "operating_cash_tax", "depreciation", "capex", "increase_in_wc"}


def exact_fields(record, fields, optional=frozenset()):
    if not isinstance(record, dict) or not fields <= record.keys() <= fields | optional:
        raise ValueError("Missing or unsupported fields")


def number(record, field, *, nonnegative=False):
    value = record[field]
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f"{field} must be a finite number")
    if nonnegative and value < 0:
        raise ValueError(f"{field} must be nonnegative in this model")
    return value


def fiscal_date(value):
    if not isinstance(value, str):
        raise ValueError("Fiscal date must be YYYY-MM-DD")
    parsed = date.fromisoformat(value)
    if value != parsed.isoformat():
        raise ValueError("Fiscal date must be YYYY-MM-DD")
    return parsed


def finite(value):
    if not math.isfinite(value):
        raise ValueError("Calculation exceeded the supported numeric range")
    return value


def required_earnings(bid, explicit_pv, factor, rate, growth, roic):
    terminal = finite((bid - explicit_pv) * factor)
    fcff = finite(terminal * (rate - growth))
    retention = 1 - growth / roic
    nopat = None
    if retention == 0:
        status = "no_unique_nopat" if terminal == 0 else "incompatible_with_full_reinvestment"
    elif fcff <= 0:
        status = "incompatible_with_positive_terminal_profit"
    else:
        status = "conditional_single_driver"
        nopat = finite(fcff / retention)
    repriced = None
    if nopat is not None:
        forward_terminal = (nopat * retention) / (rate - growth)
        repriced = finite(explicit_pv + forward_terminal / factor)
    return {"offered_operating_ev": bid, "forward_check_operating_ev": repriced,
            "implied_terminal_value": terminal,
            "required_next_fcff": fcff, "required_next_nopat": nopat, "status": status}


def calculate(record):
    exact_fields(record, FIELDS, OPTIONAL)
    if (record["method"], record["discount_basis"]) != ("FCFF", "WACC"):
        raise ValueError("Only FCFF discounted at WACC is supported")
    if not isinstance(record["units"], str) or not record["units"].strip():
        raise ValueError("Specify a single nominal currency and scale")
    start = fiscal_date(record["as_of"])
    is_month_end = start.day == monthrange(start.year, start.month)[1]
    convention = record.get("year_end_convention", "month_end" if is_month_end else "anniversary")
    if convention not in ("month_end", "anniversary"):
        raise ValueError("year_end_convention must be month_end or anniversary")
    if convention == "month_end" and not is_month_end:
        raise ValueError("month_end convention requires a month-end as_of")
    rate = number(record, "wacc")
    growth = number(record, "stable_growth", nonnegative=True)
    roic = number(record, "incremental_roic")
    if rate <= growth or roic <= 0 or growth > roic:
        raise ValueError("Requires WACC > g >= 0 and positive ROIC >= g")
    cash = None if record.get("surplus_cash") is None else number(record, "surplus_cash", nonnegative=True)
    debt = None if record.get("funded_debt") is None else number(record, "funded_debt", nonnegative=True)
    if not isinstance(record["years"], list) or not record["years"]:
        raise ValueError("Provide consecutive full forecast years")
    rows = []
    for t, year in enumerate(record["years"], start=1):
        exact_fields(year, YEAR_FIELDS)
        end = fiscal_date(year["end"])
        last_day = monthrange(start.year + t, start.month)[1]
        expected_day = last_day if convention == "month_end" else min(start.day, last_day)
        if (end.year, end.month) != (start.year + t, start.month) or end.day != expected_day:
            raise ValueError("Forecast ends must match the selected annual date convention")
        nopat = number(year, "ebit") - number(year, "operating_cash_tax", nonnegative=True)
        reinvestment = (number(year, "capex", nonnegative=True)
                        - number(year, "depreciation", nonnegative=True) + number(year, "increase_in_wc"))
        fcff = finite(nopat - reinvestment)
        rows.append({"end": end.isoformat(), "nopat": nopat, "fcff": fcff, "pv_fcff": fcff / (1 + rate) ** t})
    if rows[-1]["nopat"] <= 0:
        raise ValueError("A positive mature NOPAT is required for this terminal model")
    terminal_fcff = rows[-1]["nopat"] * (1 + growth) * (1 - growth / roic)
    terminal_value = terminal_fcff / (rate - growth)
    factor = finite((1 + rate) ** len(rows))
    pv_terminal = finite(terminal_value / factor)
    explicit_pv = math.fsum(row["pv_fcff"] for row in rows)
    ev = finite(explicit_pv + pv_terminal)
    equity = None if cash is None or debt is None else finite(ev + cash - debt)
    result = {"as_of": start.isoformat(), "units": record["units"], "year_end_convention": convention, "forecast": rows,
              "terminal_fcff": terminal_fcff, "terminal_value_at_last_year_end": terminal_value,
              "pv_terminal": pv_terminal, "operating_ev": ev, "aggregate_equity": equity,
              "bridge_status": "incomplete" if equity is None else "conditional_two_item_bridge"}
    if "offered_operating_ev" in record:
        bid = number(record, "offered_operating_ev", nonnegative=True)
        result["price_test"] = required_earnings(bid, explicit_pv, factor, rate, growth, roic)
    return result


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON field")
        result[key] = value
    return result


if __name__ == "__main__":
    try:
        result = calculate(json.load(sys.stdin, object_pairs_hook=unique_fields))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, OverflowError, ArithmeticError, RecursionError) as error:
        print(f"Invalid operating case: {error}", file=sys.stderr)
        sys.exit(2)

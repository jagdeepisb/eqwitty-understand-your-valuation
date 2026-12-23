"""Compare net primary proceeds with payments, in clearing order and whole minor units."""


def coverage(opening, reserve, primary, costs, events):
    """Place one 'close' marker among ordered signed changes. Include operating and debt flows."""
    if any(type(x) is not int for x in (opening, reserve, primary, costs)) or min(reserve, primary, costs) < 0:
        raise ValueError("Invalid amount")
    if events.count("close") != 1:
        raise ValueError("One closing event is required")
    balance = opening
    first = 0 if balance < reserve else None
    lowest = balance - reserve
    for index, event in enumerate(events, 1):
        if event == "close":
            event = primary - costs
        if type(event) is not int:
            raise ValueError("Missing or invalid settlement")
        balance += event
        if balance < reserve and first is None:
            first = index
        lowest = min(lowest, balance - reserve)
    return {"sufficient": lowest >= 0, "gap": max(0, -lowest), "first_breach": first}

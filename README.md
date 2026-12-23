<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/banner-mobile-dark.svg">
    <source media="(max-width: 600px)" srcset="assets/banner-mobile-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img src="assets/banner-light.svg" alt="eqwitty. Open Methodologies" width="900">
  </picture>
</p>

# Understand Your Valuation

A founder asking “What is my business worth?” may need a sale estimate, the ownership cost of a financing, or a payout calculation. Each question needs different evidence. Start with the decision you actually face.

**[Website prompt](prompts/website.md)** · Copy this version for the guided workflow. It checks the source revision, requests editable outputs and records any access or delivery limits. Use the standalone prompt if you prefer to work offline.

[Read the methodology](methodology.md) · [Copy the master prompt](prompts/master.md) · [Open the decision record](templates/decision-record.md)

## Choose a starting point

| Your question | Start here |
| --- | --- |
| We have a prototype. Can we defend a number yet? | [Work through a case with no monetary conclusion](examples/decisions.md#prototype-without-a-price-anchor) |
| What do our operating cash flows and comparable companies support? | [Follow the forecast, peer screen and equity bridge](examples/operating.md) |
| What will this financing cost me in ownership or exit proceeds? | [Trace company cash, shares and preference rights](examples/decisions.md#primary-and-secondary-at-one-closing) |
| Does a buyer’s price make sense, and how much cash would I receive? | [Test the bid, escrow and earnout](examples/offer-review.md) |
| Will we have enough cash before the round closes? | [Check funding dates and pool dilution](examples/offer-review.md#can-a-financing-arrive-in-time) |
| What would an investor need to earn? | [Compare two exit dates](examples/decisions.md#an-investors-return-hurdle) |

## Use it with an AI assistant

The [full prompt](prompts/master.md) works offline when pasted with your decision and authorized inputs. If your assistant can read this repository, you can use this shorter invocation.

```text
Use this repository on GitHub.
jagdeepisb/eqwitty-understand-your-valuation
Pin an accessible release or exact
candidate commit. Read prompts/master.md
and its named files at that commit.
My decision and authorized materials:
[insert here]
Return the decision record, calculations
and evidence gaps. Identify any files
or checks you could not access.
```

## Read or share a working copy

Download the [standalone reading edition](resources/reading-edition.html) and open it in a browser. It includes the methodology, cases, editable workpaper text and a button to copy the complete prompt. It works offline.

## What you receive

A decision record names the claim, date and basis, shows which methods the evidence supports, and traces each material figure to an input. It distinguishes company proceeds from shareholder proceeds. When the evidence cannot support a value, the record says what is still knowable and which document would change the answer.

[Method eligibility and founder routes](methodology.md) · [Editable workpapers](templates/decision-record.md) · [Research sources](research/sources.md)

## Use the files

[Open the offline reader](resources/reading-edition.html) · [Sources and limits](research/sources.md) · [How to verify this edition](RELEASE.md)

Download and extract the repository first. Keep your completed work in a separate private folder. The examples are fictional. Review the evidence, timing and assumptions before relying on a conclusion.

## Licensing

Original methodology, educational content, prompts and instructional templates use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original code, scripts and automated tests use [MIT](LICENSES/MIT.txt). All rights reserved for Eqwitty branding, logos and visual identity. Fonts and other third-party material retain their own terms.

See the [licensing guide](LICENSE.md) for attribution and mixed files, and [notices](NOTICE.md) for credits and third-party rights.

**eqwitty.** · [tryeqwitty.com](https://tryeqwitty.com)

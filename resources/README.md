# Using the reading edition

Open the downloaded HTML file in a browser to read the founder methodology, follow the worked cases, or copy the complete prompt and decision record. The copy buttons select the text for manual copying if the browser denies clipboard access. The edition includes its two licensed font files, diagrams where present, typography and content. External research links are optional.

## Rebuild from the Markdown

Use Python 3.12 and Python-Markdown 3.7. Obtain the two exact public static fonts listed in [the rights inventory](../NOTICE.md). The renderer verifies their SHA-256 before use. From the repository root, run the following command with local copies of those files. Choose a new output path.

```sh
python tools/build_reading_edition.py SpaceGrotesk-Bold.ttf DMSans-Regular.ttf > valuation-reading.html
```

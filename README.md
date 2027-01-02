# Inventory Operations Analytics

**Two shelves. 72 items each. Same 12 minutes of counting. Why did one take 10 minutes longer?**

I built this Excel time study to separate counting time from the work around it. In this example, reviewing discrepancies accounts for eight extra minutes and waiting accounts for two. Paperwork takes the same time on both shelves.

[Try the interactive model](https://labs.builtbyeverholt.com/inventory-operations-analytics/) · [Open the Excel workbook](./Inventory-Operations.xlsx) · [View the Python generator](./build.py) · [See the tests](./test_demo.py)

All six sessions use invented data from a fictional art supply shop. The results illustrate how the model works. They make no claims about workplace performance or savings.

## Where the time went

| Section | Items | Counting | Review | Paperwork | Waiting | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Watercolors | 72 | 12 min | 0 min | 2 min | 0 min | 14 min |
| Brushes | 72 | 12 min | 8 min | 2 min | 2 min | 24 min |

Both shelves have a counting pace of **360 items per hour**. Across all six sessions, 420 items take 70 minutes to count and 106 minutes to finish. Including 16 minutes of review, 11 of paperwork and 9 of waiting brings the overall rate to **238 items per hour**, rounded.

## Test a change

1. Open the interactive model or download the workbook and open the **Count study** sheet.
2. Change the Brushes review time from **8 to 4 minutes** using the slider or cell **E9**.
3. Compare the total time and overall rate. In Excel, check **H9** and **I9**.

The model now shows 20 minutes for Brushes and 216 items per hour, up from 180. Counting pace stays the same.

**Would I shorten the review?** First I'd compare how many errors each approach catches. A faster review could leave more mistakes in the inventory.

## Method

Each row covers one session. Count, review, paperwork and waiting are mutually exclusive minutes. The overall rate divides the sum of items by total elapsed hours, which weights each session by time. A zero duration returns a blank rate. Use only invented, nonnegative whole numbers.

## Rebuild and test

Use Python 3 with XlsxWriter and openpyxl. Run these commands in this directory.

```sh
python -m pip install XlsxWriter openpyxl
python build.py
python test_demo.py
```

The generator uses only hard-coded fictional examples. The test checks baseline values, formula presence and package contents. To test live recalculation, use the workbook exercise above.

## Development journal

**28 December 2026 · First model.** I separated hands-on count time from the rest of a session. The starting example contains 420 items across 106 minutes, including 70 minutes of counting. Next I want to compare two review approaches with deliberately planted mistakes and report both elapsed time and errors caught.

## Publishing boundary

Keep all examples synthetic. Do not submit workplace data, screenshots, identifying details, or operational exports in issues, commits, or pull requests.

# Inventory Operations Analytics

**Active development** · [Development journal and interactive example](https://labs.builtbyeverholt.com/inventory-operations-analytics/)

Two shelves hold 72 items each. Both take 12 minutes to count. Why does one take 14 minutes to finish and the other 24?

This Excel model uses six fictional sections of an art supply shop. All quantities and times were invented for the demonstration. No workplace data, observed performance, or savings claims are included.

## Try the workbook

[Download the Excel example](./Inventory-Operations.xlsx) and open it in Excel. Compare Watercolors with Brushes. Change the blue review time in E9 from 8 to 4 minutes. Check the calculated results in green.

| Section | Items | Count | Review | Paperwork | Waiting | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Watercolors | 72 | 12 | 0 | 2 | 0 | 14 min |
| Brushes | 72 | 12 | 8 | 2 | 2 | 24 min |

Both examples have the same counting pace of 360 items per hour. The shorter review changes the total for Brushes to 20 minutes. Overall throughput for that section goes from 180 to 216 items per hour. This is a hypothetical comparison. The model cannot tell whether a shorter review would preserve accuracy.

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

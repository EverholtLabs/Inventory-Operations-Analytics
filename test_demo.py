"""Check the independent demo, including cached results for offline previews."""
from zipfile import ZipFile
from openpyxl import load_workbook

path = 'Inventory-Operations.xlsx'
with ZipFile(path) as archive:
    assert not any(k in name.lower() for name in archive.namelist()
                   for k in ['externallinks', 'embeddings', 'connections', 'vbaproject', 'comments', 'customxml'])
    assert all(b'TargetMode="External"' not in archive.read(p)
               for p in archive.namelist() if p.endswith('.rels'))
book = load_workbook(path, data_only=True)
assert book.sheetnames == ['Count study']
sheet = book.active
assert sheet.sheet_state == 'visible'
assert [sheet[f'{key}14'].value for key in 'CDEFGH'] == [420, 70, 16, 11, 9, 106]
assert sheet['I9'].value == 180 and sheet['C17'].value == 360
assert abs(sheet['C18'].value - 420*60/106) < 1e-7
assert load_workbook(path).active['H9'].value == '=SUM(D9:G9)'
print('Demo checks passed')

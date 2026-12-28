"""Build a self-contained Excel example. No external data sources."""
import xlsxwriter as x
from string import ascii_uppercase

# Fictional art shop. Each row represents a single counting session.
# Section, items checked, count minutes, review minutes, paperwork minutes, waiting minutes.
rows = [
    ('Watercolors', 72, 12, 0, 2, 0),
    ('Brushes', 72, 12, 8, 2, 2),
    ('Sketchbooks', 36, 6, 0, 1, 1),
    ('Markers', 96, 16, 6, 2, 0),
    ('Pencils', 120, 20, 2, 2, 0),
    ('Canvas', 24, 4, 0, 2, 6),
]
book = x.Workbook('Inventory-Operations.xlsx')
sheet = book.add_worksheet('Count study')
sheet.hide_gridlines(2)
sheet.set_column('A:A', 3)
sheet.set_column('B:B', 21)
sheet.set_column('C:I', 14)
sheet.set_column('J:J', 3)
sheet.set_default_row(23)
sheet.freeze_panes(7, 2)
sheet.set_landscape()
sheet.fit_to_pages(1, 1)
sheet.print_area('A1:J26')


def fmt(bg, fg, size=11, bold=False, num='General'):
    return book.add_format(dict(bg_color=bg, font_color=fg, font_size=size,
                                bold=bold, valign='vcenter', indent=1,
                                text_wrap=True, num_format=num))


title = fmt('#163451', 'white', 17, True)
band = fmt('#12675F', 'white', 11, True)
note = fmt('#EDF3F6', '#18354A')
inputs = fmt('#EFF6FF', '#145399')
calc = fmt('#E2F3EF', '#165249', num='0.0')
sheet.set_row(1, 38)
sheet.merge_range('B2:I2', 'Inventory operations   /   Art supply shop', title)
sheet.merge_range('B3:I3', 'Synthetic example  •  Six sections  •  All durations in minutes', band)
sheet.merge_range('B5:I5', 'Edit the blue values to test a scenario. Green cells recalculate. Each minute belongs to one activity.', note)
sheet.set_row(4, 34)
sheet.set_row(6, 37)
sheet.write_row('B7', ['Section', 'Items', 'Count', 'Review', 'Paperwork', 'Waiting', 'Total min', 'Items / hr'], band)
for i, row in enumerate(rows, 8):
    sheet.write_row('B'+str(i), row, inputs)
    elapsed = sum(row[2:])
    sheet.write_formula(f'H{i}', f'=SUM(D{i}:G{i})', calc, elapsed)
    sheet.write_formula(f'I{i}', f'=IF(H{i}>0,C{i}*60/H{i},"")', calc, row[1]*60/elapsed)
sheet.data_validation('C8:G13', {'validate':'integer', 'criteria':'>=', 'value':0})
sheet.write('B14', 'All sections', band)
totals = [sum(group) for group in zip(*[r[1:] for r in rows])]
totals.append(sum(totals[1:]))
for key, n in zip(ascii_uppercase[2:8], totals):
    sheet.write_formula(key+'14', f'=SUM({key}8:{key}13)', band, n)
sheet.write_formula('I14', '=IF(H14>0,C14*60/H14,"")', band, totals[0]*60/totals[-1])
sheet.merge_range('B16:I16', 'What explains the difference?', band)
for i, (label, formula, result, detail) in enumerate([
    ('Counting pace', '=IF(D14>0,C14*60/D14,"")', totals[0]*60/totals[1], 'Items per hour spent directly checking inventory.'),
    ('Overall pace', '=I14', totals[0]*60/totals[-1], 'Items per hour including review, paperwork and waiting.'),
    ('Other minutes', '=SUM(E14:G14)', sum(totals[2:5]), 'Includes necessary work. Assess the causes before proposing changes.')
], 17):
    sheet.write('B'+str(i), label, note)
    sheet.write_formula('C'+str(i), formula, calc, result)
    sheet.merge_range(f'D{i}:I{i}', detail, note)
    sheet.set_row(i-1, 32)
sheet.merge_range('B21:I21', 'Try it   /   A controlled comparison', band)
for i, line in enumerate([
    'Compare Watercolors and Brushes. The starting examples have equal quantities and equal hands-on counting time.',
    'Change Brushes review time from 8 to 4 minutes. Watch the overall pace change while the counting pace stays fixed.',
    'This is a hypothetical scenario. A real trial would also need evidence that accuracy and required checks were preserved.'
], 22):
    sheet.merge_range(f'B{i}:I{i}', line, note)
    sheet.set_row(i-1, 34)
book.close()

from openpyxl import Workbook
from pathlib import Path

def export_tests_to_excel(tests, out_path):
    wb = Workbook()
    ws = wb.active
    ws.append(['id','requirement_id','given','when','then','criticality'])
    for t in tests:
        ws.append([t.get('id'), t.get('requirement_id'), t.get('given'), t.get('when'), t.get('then'), t.get('criticality')])
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    return str(out)

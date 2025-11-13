from openpyxl import Workbook
from pathlib import Path
Path('data/specs').mkdir(parents=True, exist_ok=True)
# create a simple ECU spec text
(Path('data/specs/ecu_spec_en.txt')).write_text('''ECU signals: engine_rpm, vehicle_speed, oil_temp
Thresholds: 100.0 C, 5.0 V
Modes: mode_NORMAL, mode_FAILSAFE
Requirements:
- When engine_rpm > 7000 then signal overrev triggers fault
- When oil_temp >= 120 C then shutdown''', encoding='utf-8')
# BMS spec as xlsx
wb = Workbook()
ws = wb.active
ws.append(['parameter','value'])
ws.append(['cell_count','12'])
ws.append(['charge_voltage_V','4.2'])
wb.save('data/specs/bms_spec_fr.xlsx')

(Path('data/specs/flight_ctrl_spec_fr.txt')).write_text('''capteurs: accelerometre, gyroscope
seuils: 5 deg/s, 250 m/s
modes: mode_ARMED, mode_DISARMED''', encoding='utf-8')
print('seeded data in data/specs')

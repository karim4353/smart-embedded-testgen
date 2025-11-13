# API Reference (minimal)

Endpoints:
- POST /generate  - body: { 'spec_path': 'data/specs/ecu_spec_en.txt' }
- POST /simulate  - body: { 'tests': <generated tests> }
- POST /feedback  - body: { 'results': <simulation results> }

See backend/app.py for implementation.

import uuid
def generate_tests(entities):
    """Generate simple Given/When/Then test cases from parsed entities."""
    signals = entities.get('signals', [])
    thresholds = entities.get('thresholds', [])
    modes = entities.get('modes', [])
    tests = []
    # basic combinatorial generation (small)
    for i, s in enumerate(signals[:5]):
        t = {'id': str(uuid.uuid4()), 'requirement_id': f'R-{i+1}', 'given': f'system in nominal state', 
             'when': f'signal {s} toggles', 'then': f'{s} should be handled without fault', 'criticality':'medium'}
        tests.append(t)
    # threshold-based tests
    for j, th in enumerate(thresholds[:3]):
        t = {'id': str(uuid.uuid4()), 'requirement_id': f'TH-{j+1}', 'given': 'sensor available',
             'when': f'value reaches {th}', 'then': 'system triggers corresponding response', 'criticality':'high'}
        tests.append(t)
    # mode tests
    for k, m in enumerate(modes[:3]):
        t = {'id': str(uuid.uuid4()), 'requirement_id': f'M-{k+1}', 'given': f'system in {m}',
             'when': 'command executed', 'then': 'mode-specific behaviour observed', 'criticality':'low'}
        tests.append(t)
    return tests

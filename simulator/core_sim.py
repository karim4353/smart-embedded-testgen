def run_simulation_for_test(test):
    """Very lightweight simulation: heuristics to 'pass' or 'fail' a test."""
    # heuristics: if 'high' criticality and 'value' in when -> fail 10% randomly
    when = test.get('when','').lower()
    crit = test.get('criticality','medium').lower()
    if 'error' in when or 'fault' in when:
        return 'fail'
    if crit == 'high' and 'reach' in when:
        return 'fail'
    # otherwise pass
    return 'pass'

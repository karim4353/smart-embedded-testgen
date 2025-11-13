from simulator.core_sim import run_simulation_for_test

def run_tests(tests):
    results = []
    for t in tests:
        res = run_simulation_for_test(t)
        results.append({'test_id': t.get('id'), 'status': res})
    return results

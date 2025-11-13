from simulator.core_sim import run_simulation_for_test
def run(tests):
    return [ {'id': t.get('id'), 'status': run_simulation_for_test(t)} for t in tests ]

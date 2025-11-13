from backend import test_verifier
def test_run_tests_empty():
    res = test_verifier.run_tests([])
    assert res == []

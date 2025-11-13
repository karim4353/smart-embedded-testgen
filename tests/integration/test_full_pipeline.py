from backend import nlp_parser, test_generator, test_verifier
def test_pipeline():
    entities = nlp_parser.parse_spec('data/specs/ecu_spec_en.txt')
    tests = test_generator.generate_tests(entities)
    results = test_verifier.run_tests(tests)
    assert isinstance(results, list)

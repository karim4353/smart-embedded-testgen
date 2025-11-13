from backend import test_generator, nlp_parser
def test_generate_small():
    entities = nlp_parser.parse_spec('data/specs/ecu_spec_en.txt')
    tests = test_generator.generate_tests(entities)
    assert isinstance(tests, list)
    assert len(tests) > 0

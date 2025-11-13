from backend import nlp_parser
def test_parse_spec_exists():
    res = nlp_parser.parse_spec('data/specs/ecu_spec_en.txt')
    assert 'signals' in res
    assert isinstance(res['signals'], list)

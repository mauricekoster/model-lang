from model_lang.parser import *

def test_parse_string(model_parser):
    m = model_parser.parse("object ()")
    assert isinstance(m, ModelComponent)

def test_parse_file(model_parser):
    m = model_parser.parse_file("examples/test.apx")
    assert isinstance(m, ModelComponent)
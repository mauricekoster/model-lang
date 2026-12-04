from model_lang.objects import *

def test_string_like_value(model_parser):
    p = model_parser.parse("""page (
        name: Login page
    )
""")

    assert isinstance(p, ModelComponent)

    assert p.name == 'Login page'


def test_string(model_parser):
    p = model_parser.parse("""page (
        name: "Login page"
    )
""")

    assert isinstance(p, ModelComponent)

    assert p.name == 'Login page'


def test_number(model_parser):
    p = model_parser.parse("""page (
        sequence: 10
    )
""")

    assert isinstance(p, ModelComponent)

    assert p.sequence == 10

def test_number_decimals(model_parser):
    p = model_parser.parse("""page (
        sequence: 10.11
    )
""")

    assert isinstance(p, ModelComponent)

    assert p.sequence == 10.11

def test_number_negative(model_parser):
    p = model_parser.parse("""page (
        sequence: -10
    )
""")

    assert isinstance(p, ModelComponent)

    assert p.sequence == -10

def test_start_with_number_but_isnt(model_parser):
    p = model_parser.parse("""page (
        sequence: 10XYZ10
    )
""")

    assert isinstance(p, ModelComponent)

    assert p.sequence == '10XYZ10'

def test_boolean(model_parser):
    p = model_parser.parse("""page (
        A: true
        B: false
    )
""")

    assert isinstance(p, ModelComponent)

    assert p.A == True
    assert p.B == False


def test_complex(model_parser):
    p = model_parser.parse("""page (
        map: {
            value: 123
        }
        
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.map['value'] == 123


def test_multiline_array_of_strings(model_parser):
    p = model_parser.parse("""page (
        list: [
            foo
            bar
            some words
        ]
        
    )
""")
    assert isinstance(p, ModelComponent)

    assert p.list == ['foo', 'bar', 'some words']


def test_oneline_array_of_words(model_parser):
    p = model_parser.parse("""page (
        list: [ foo bar baz ]
        
    )
""")
    assert isinstance(p, ModelComponent)

    assert p.list == ['foo', 'bar', 'baz']


def test_multiline_array_of_numbers(model_parser):
    p = model_parser.parse("""page (
        list: [
            1
            2
            3
        ]
        
    )
""")
    assert isinstance(p, ModelComponent)

    assert p.list == [1, 2, 3]

def test_singleline_array_of_numbers(model_parser):
    p = model_parser.parse("""page (
        list: [ 1 2 3 ]
    )
""")
    assert isinstance(p, ModelComponent)

    assert p.list == [1, 2, 3]


def test_multiline(model_parser):
    p = model_parser.parse("""page (
            code:
            ```test
            codeblock
            ```
        )
""")
    
    assert isinstance(p, ModelComponent)
    assert p.code == "```test\ncodeblock\n```"

def test_multiline_back(model_parser):
    p = model_parser.parse("""page (
            code: ```test
            codeblock
            ```
        )
""")
    
    assert isinstance(p, ModelComponent)
    assert p.code == "```test\ncodeblock\n```"
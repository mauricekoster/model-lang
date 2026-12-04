from model_lang.parser import *
import pytest

def test_empty_component_0(model_parser):
    p = parse_model("""page A (
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id == 'A'

def test_empty_component_1(model_parser):
    p = parse_model("""page (
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

def test_empty_component_2(model_parser):
    p = parse_model("""page (
    )

    
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None



def test_multiple_components(model_parser):
    p = parse_model("""page A (
    )

    page B (
    )
""")

    assert isinstance(p[0], ModelComponent)
    assert isinstance(p[1], ModelComponent)


def test_direct_property_1(model_parser):
    p = parse_model("""page (
        name: Login
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    assert p.name == 'Login'

def test_direct_property_2(model_parser):
    p = parse_model("""page (
        name: Login
        title: Title
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    assert p.name == 'Login'
    assert p.title == 'Title'

def test_direct_property_array(model_parser):
    p = parse_model("""page (
        name: Login
        sequence: [ 1 2 3.14 ]
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    assert p.name == 'Login'
    assert p.sequence == [1, 2, 3.14]


def test_group(model_parser):
    p = parse_model("""page (
        name: Login
        
        group {
            foo: bar
        }
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    assert p.group.foo == 'bar'



def test_group_override(model_parser):
    p = parse_model("""page (
        name: Login
        
        group {
            foo: bar
        }

        group {
            abc: xyz
        }
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    with pytest.raises(AttributeError):
        assert p.group.foo
    assert p.group.abc == 'xyz'


def test_two_groups(model_parser):
    p = parse_model("""page (
        name: Login
        
        group {
            foo: bar
        }

        settings {
            abc: xyz
        }
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    assert p.group.foo == 'bar'
    assert p.settings.abc == 'xyz'



def test_child(model_parser):
    p = parse_model("""page (
        name: Login
        

        button A (
            label: xyz
        )
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    assert len(p.button) == 1
    assert len(p.get('button')) == 1

def test_two_of_the_same_child(model_parser):
    p = parse_model("""page (
        name: Login
        
        button A (
            label: abc
        )
        button B (
            label: xyz
        )
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    assert len(p.button) == 2

def test_different_children(model_parser):
    p = parse_model("""page (
        name: Login
        
        button A (
            label: abc
        )
        button B (
            label: xyz
        )

        label (
            text: Hello
        )
    )
""")

    assert isinstance(p, ModelComponent)
    assert p.component_type == 'page'
    assert p.component_id is None

    assert len(p.button) == 2
    assert len(p.label) == 1
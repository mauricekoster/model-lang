from model_lang.objects import *
import pytest


def test_model_component():
    m = ModelComponent('test', 'A', dict(type='XYZ'))
    assert isinstance(m, ModelComponent)
    assert m.component_type == 'test'
    assert m.component_id == 'A'
    assert m.properties['type'] == 'XYZ'

    assert m.type == 'XYZ'

    assert m.get('unknown') is None
    assert m.get('default', []) == []


def test_model_component_get_prop():
    m = ModelComponent('test', 'A', dict(type='XYZ'))
    assert isinstance(m, ModelComponent)
    assert m.component_type == 'test'
    assert m.component_id == 'A'
    
    assert m.properties['type'] == 'XYZ'

    assert m.type == 'XYZ'

    assert m.get('type') == 'XYZ'


def test_model_component_get_as_list_1():
    m = ModelComponent('test', 'A', 
                       dict(
                           simple='XYZ',
                           more=[1, 2, 3]
                        ))
    assert isinstance(m, ModelComponent)
    assert m.component_type == 'test'
    assert m.component_id == 'A'
    

    assert m.get_as_list('simple') == ['XYZ']
    assert m.get_as_list('more') == [1, 2, 3]
    assert m.get_as_list('unknown') is None

def test_model_component_get_as_list_2():
    m = ModelComponent('test', 'A', 
                       dict(
                           simple='XYZ',
                           more=[1, 2, 3]
                        ))
    assert isinstance(m, ModelComponent)
    assert m.component_type == 'test'
    assert m.component_id == 'A'

    assert m.get_as_list('unknown', []) == []


def test_model_component_attr_err():
    m = ModelComponent('test', 'A')

    with pytest.raises(AttributeError):
        assert m.world == 'world!'

def test_model_component_direct_properties():
    m = ModelComponent('test', 'A')
    assert isinstance(m, ModelComponent)

    m.add_property('ultimate_answer', 42)

    assert m.ultimate_answer == 42


def test_model_group_1():
    m = ModelGroup()

    m.add('hello', 'world!')

    assert m.hello == 'world!'

def test_model_group_2():
    m = ModelGroup()

    m.hello = 'world!'

    assert m.hello == 'world!'


def test_model_group_3():
    m = ModelGroup(initial_data=dict(type='XYZ'))

    assert m.type == 'XYZ'


def test_model_group_list():
    m = ModelGroup(initial_data=dict(
        simple='XYZ',
        more=[1, 2, 3]
        ))

    assert m.get_as_list('simple') == ['XYZ']
    assert m.get_as_list('more') == [1, 2, 3]
    assert m.get_as_list('unknown') is None
    assert m.get_as_list('default', []) == []

def test_model_group_attr_error():
    m = ModelGroup()

    m.hello = 'world!'
    with pytest.raises(AttributeError):
        assert m.world == 'world!'


def test_model_component_add_group_1():
    m = ModelComponent('test', 'A')
    assert isinstance(m, ModelComponent)

    g = ModelGroup(initial_data=dict(type='XYZ'))
    
    m.add_group('test', g)

    assert m.test.type == 'XYZ'
    assert m.get('test').type == 'XYZ'


def test_model_component_add_group_2():
    m = ModelComponent('test', 'A')
    assert isinstance(m, ModelComponent)
    
    m.add_group('test', dict(type='XYZ'))

    assert m.test.type == 'XYZ'

def test_model_component_add_group_3():
    m = ModelComponent('test', 'A')
    assert isinstance(m, ModelComponent)

    with pytest.raises(AttributeError):
        m.add_group('test', 42)


def test_model_component_add_child_1():
    m = ModelComponent('test', 'A')
    assert isinstance(m, ModelComponent)

    c = ModelComponent('child', initial_data=dict(type='XYZ'))
    
    m.add_child('test', c)

    assert len(m.test) == 1

def test_model_component_add_child_2():
    m = ModelComponent('test', 'A')
    assert isinstance(m, ModelComponent)
    
    m.add_child('test', ModelComponent('child', initial_data=dict(type='ABC')))
    m.add_child('test', ModelComponent('child', initial_data=dict(type='XYZ')))

    assert len(m.test) == 2

def test_model_component_add_child_3():
    m = ModelComponent('test', 'A')
    assert isinstance(m, ModelComponent)
    
    m.add_child('test', ModelComponent('child', initial_data=dict(type='ABC')))
    m.add_child('test', ModelComponent('child', initial_data=dict(type='XYZ')))

    m.add_child('other', ModelComponent('foo', initial_data=dict(type='bar')))

    assert len(m.test) == 2
    assert len(m.other) == 1
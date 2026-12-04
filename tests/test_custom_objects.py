from model_lang.parser import *

def test_custom_compenent_object():
    class SillyComponent(ModelComponent):
        @property
        def name(self):
            return self.get('name')

    parser = ModelParser({'silly': SillyComponent})

    silly = parser.parse("""silly A (
            name: test
            )""")

    assert isinstance(silly, SillyComponent)

    assert silly.name == 'test'


def test_custom_compenent_object_2():
    class SillyComponent(ModelComponent):
        @property
        def name(self):
            return self.properties.get('name', None)

    parser = ModelParser({'silly': SillyComponent})

    silly = parser.parse("""silly A (
            name: test
            )""")

    assert isinstance(silly, SillyComponent)

    assert silly.name == 'test'


def test_custom_group():
    class SillyComponent(ModelComponent):
        @property
        def name(self):
            return self.get('name')

    class SillyGroup(ModelGroup):
        @property
        def name(self):
            return self.get('name')

    parser = ModelParser({
        'object': SillyComponent,
        
        }, {
            'object': {
                'silly': SillyGroup
            }
        })

    silly = parser.parse("""object A (
            name: test
            silly {
                name: Test        
            }
        )""")

    assert type(silly) is SillyComponent
    assert silly.name == 'test'
    assert type(silly.silly) is SillyGroup
    assert silly.silly.name == 'Test'


def test_custom_child_component_object():
    class SillyComponent(ModelComponent):
        @property
        def name(self):
            return self.get('name')

    class SillyButtonComponent(ModelComponent):
        @property
        def name(self):
            return self.get('name')

    parser = ModelParser({
        'silly': SillyComponent,
        'button': SillyButtonComponent
        })

    silly = parser.parse("""silly A (
            name: test
            label (
                text: Hi
            )
            button (
                name: hello
            )
        )""")

    assert isinstance(silly, SillyComponent)
    assert isinstance(silly.button[0], SillyButtonComponent)
    assert type(silly.label[0]) is ModelComponent
    assert silly.name == 'test'
    assert silly.button[0].name == 'hello'

def test_custom_child_component_object_2():
    class SillyComponent(ModelComponent):
        @property
        def name(self):
            return self.get('name')

    class SillyButtonComponent(ModelComponent):
        @property
        def name(self):
            return self.get('name')

    parser = ModelParser({
        'silly': SillyComponent,
        
        },
        child_object_map={
            'silly': {
                'button': SillyButtonComponent
            }
            
        })

    silly1 = parser.parse("""silly A (
            name: test
            button (
                name: hello
            )
        )""")

    assert isinstance(silly1, SillyComponent)
    assert isinstance(silly1.button[0], SillyButtonComponent)
    assert silly1.name == 'test'
    assert silly1.button[0].name == 'hello'

    silly2 = parser.parse("""normal A (
                name: test
                button (
                    name: hello
                )
            )""")

    assert isinstance(silly2, ModelComponent)
    assert isinstance(silly2.button[0], ModelComponent)


def test_custom_child_component_object_3():
    class SillyComponent(ModelComponent):
        @property
        def name(self):
            return self.get('name')

    class ButtonComponent(ModelComponent):
        @property
        def name(self):
            return self.get('name')

    class SillyLabelComponent(ModelComponent):
        pass

    parser = ModelParser({
        'silly': SillyComponent,
        'button': ButtonComponent
        },
        child_object_map={
            'silly': {
                'label': SillyLabelComponent
            }
            
        })

    silly1 = parser.parse("""silly A (
            name: test
            button (
                name: hello
            )
        )""")

    assert isinstance(silly1, SillyComponent)
    assert isinstance(silly1.button[0], ButtonComponent)
    assert silly1.name == 'test'
    assert silly1.button[0].name == 'hello'
    
    
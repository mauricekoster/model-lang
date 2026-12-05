
class ModelGroup():
    properties = {}
    def __init__(self, initial_data={}):
        self.properties = {}
        self.properties.update(initial_data)

    def add(self, key, value):
        self.properties[key] = value

    def get(self, name, default=None):
        if name in self.properties:
            return self.properties[name]
        
        return default

    def get_as_list(self, name, default=None):
        value = self.get(name)
        if type(value) is list:
            return value
        elif value is not None:
            return [value]
        
        return default
    
    def __getattr__(self, name):
        if name in self.__dict__['properties']:
            return self.__dict__['properties'][name]
        raise AttributeError

class ModelComponent():
    def __init__(self, component_type, component_id=None, initial_data={}):
        self.component_type = component_type
        self.component_id = component_id
        self.properties = {}
        self.properties.update(initial_data)
        self.groups = {}
        self.children = {}
    
    def add_property(self, key, value):
        self.properties[key] = value
    
    def add_group(self, key, value):
        if isinstance(value, ModelGroup):
            self.groups[key] = value
        elif type(value) is dict:
            self.groups[key] = ModelGroup(initial_data=value)
        else:
            raise AttributeError

    def add_child(self, key, child):
        if key in self.children:
            self.children[key].append(child)
        else:
            self.children[key] = [child]

    def get(self, name, default=None):
        if name in self.properties:
            return self.properties[name]
        
        if name in self.groups:
            return self.groups[name]
        
        if name in self.children:
            return self.children[name]
    
        return default

    def get_as_list(self, name, default=None):
        value = self.get(name)
        if type(value) is list:
            return value
        elif value is not None:
            return [value]
        
        return default
    
    def __getattr__(self, name):
        if name in self.__dict__['properties']:
            return self.__dict__['properties'][name]
        if name in self.__dict__['groups']:
            return self.__dict__['groups'][name]
        if name in self.__dict__['children']:
            return self.__dict__['children'][name]
        raise AttributeError
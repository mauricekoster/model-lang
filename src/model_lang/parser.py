from parsimonious import Grammar
from .objects import *
from importlib import resources as impresources
from pathlib import Path


import model_lang
from .visitor import ModelVisitor


class ModelParser:
    def __init__(self, component_object_map={}, group_object_map={}, child_object_map={}):
        inp_file = impresources.files(model_lang) / f'grammar.peg'
        with inp_file.open("rt") as f:
            template = f.read()
    
        self.grammar = Grammar(template)
        self.visitor = ModelVisitor(component_object_map, group_object_map, child_object_map)

    def parse(self, data) -> ModelComponent:
        nodes = self.grammar.parse(data)
        output = self.visitor.visit(nodes)
        return output

    def parse_file(self, model_file: str | Path):
        if type(model_file) is str:
            fn = Path(model_file)
        else:
            fn = model_file
        with fn.open('r') as f:
            data = f.read()

        return self.parse(data)


def parse_model_file(model_file: str | Path) -> ModelComponent | list[ModelComponent]:
    return ModelParser().parse_file(model_file)

def parse_model(data: str) -> ModelComponent | list[ModelComponent]:
    return ModelParser().parse(data)


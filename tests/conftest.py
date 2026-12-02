import pytest
from model_lang.parser import ModelParser


@pytest.fixture(scope='package')
def model_parser():
    return ModelParser()

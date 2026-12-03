import sys
from model_lang.parser import parse_model_file

def main() -> None: # pragma: no cover
    print("Hello from model-lang!")
    print(sys.argv)
    if len(sys.argv)>1:
        model = parse_model_file(sys.argv[1])
        print(model.name)
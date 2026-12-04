from pathlib import Path

def parse_input(file: Path) -> list[str]:

    text = []
    with open(file) as fd:
        text = fd.readlines()

    return text


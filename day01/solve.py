
from pathlib import Path

path_to_inputs = Path(__file__).with_name("input.txt")

with path_to_inputs.open(encoding="utf-8") as file:
    for line in file:
        line = line.rstrip("\n")
        print(line)

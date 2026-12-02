
from pathlib import Path

path_to_inputs = Path(__file__).with_name("input.txt")

crate_id_counts = {}
with path_to_inputs.open(encoding="utf-8") as file:
    lines = 0
    for line in file:
        lines += 1
        crate_id = line.rstrip("\n")
        # print(line)
        if crate_id and crate_id in crate_id_counts:
            crate_id_counts[crate_id] += 1
        elif crate_id:
            crate_id_counts[crate_id] = 1
    print(f"{lines} lines in file")
product = 1
for _, crate_id in sorted(zip(crate_id_counts.values(), crate_id_counts.keys()))[-3:]:
    product = product * int(crate_id)
print(f"{len(crate_id_counts)} unique ids in my personal input")
print(f"{product} is product of 3 most common")

product = 1
for _, crate_id in sorted(zip(crate_id_counts.values(), crate_id_counts.keys()))[:3]:
    product = product * int(crate_id)
print(f"{product} is product of 3 least common")

from functools import reduce
from operator import mul

with open("inputs/day1.txt", "r", encoding="utf-8") as file:
    in_ids = [int(num.strip()) for num in file]

id_ctx = dict[int, int]()

for id in in_ids:
    id_ctx[id] = id_ctx.get(id, 0) + 1

sorted_ctx = dict(sorted(id_ctx.items(), key=lambda ctx: ctx[1], reverse=True))
print(reduce(mul, list(sorted_ctx.keys())[:3]))  # 39288496

print(reduce(mul, list(sorted_ctx.keys())[-3:]))  # 102181716

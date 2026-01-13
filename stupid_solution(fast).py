from math import prod

parts = open("day12.txt").read().split("\n\n")
shapes = parts[:-1]
regions = parts[-1].splitlines()

shape_sizes = [shape.count("#") for shape in shapes]

result = 0
for region in regions:
	region = region.split(": ")
	grid_size = prod(map(int, region[0].split("x")))
	shapes_count = map(int, region[1].split())

	total_shape_size = 0
	for shape_problem in zip(shape_sizes, shapes_count):
		total_shape_size += prod(shape_problem)

	if total_shape_size * 1.36 < grid_size:
		result += 1
	
print(result)
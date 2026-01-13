# Brute Force, Sequential Execution, VERY SLOW
# Approx run time: 6-8 days

import numpy as np
from time import perf_counter

startttt = perf_counter()


def rotate_flip(shape_matrix):
	all_orientations = np.empty((8,3,3), dtype=int)
	for flip in range(2):
		if flip: shape_matrix = np.flip(shape_matrix, axis=1)
		for i in range(4):
			pos = (i) if not flip else (4+i)
			all_orientations[pos] = np.rot90(shape_matrix, k = i, axes=(0,1))

	return all_orientations


def tetris(grid, shape_details):
	
	rows, columns = grid.shape
	finall = sum(shape_details)
	finall_check = 0

	for shape_i, times_per_shape in enumerate(shape_details):
		shape_to_add = shapes_matrix[shape_i]

		k = shape_to_add.shape[0]
		efficiency_measure = 0
		added = 0

		for iteration in range(times_per_shape):
			for r in range(rows-k+1):
				for c in range(columns-k+1):
					for shape_orintation in rotate_flip(shape_to_add):

						if added == times_per_shape:
							break

						temp_grid = grid.copy()
						temp_grid[r: r+k, c:c+k] += shape_orintation

						zero_count = 0
						one_count = 0
						invalid_count = 0

						for x in temp_grid.flatten():
							if x > 1:
								invalid_count += 1
								break
							elif x == 0:
								zero_count += 1
							else:
								one_count += 1

						if invalid_count: continue

						if one_count/zero_count > efficiency_measure:
							efficiency_measure = one_count/zero_count
							grid = temp_grid
							added += 1
							finall_check += 1

	if finall_check == finall:
		return 1
	return 0


						


inpu = open("day12.txt").read().splitlines()
shapes_matrix = np.zeros((6,3,3), dtype=int)


start = 1
shape_no = 0
while start < 29:
	for appendd in range(3):
		for c_index, char in enumerate(inpu[start+appendd]):
			if char == "#":
				shapes_matrix[shape_no][appendd][c_index] = 1
	start += 5
	shape_no += 1



start = 30
lines = len(inpu)
answer = 0
while start < lines:
	line = inpu[start].split(":")
	grid_size = tuple(map(int, line[0].split("x")))
	grid = np.zeros(grid_size, dtype=int)
	shapes_to_do = list(map(int, line[1].split()))


	answer += tetris(grid, shapes_to_do)
	print(line[1], perf_counter() - startttt)
	startttt = perf_counter()
	start += 1 	

print(answer)

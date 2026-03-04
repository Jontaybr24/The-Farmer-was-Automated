def isEven(num):
	return num % 2 == 0

def checkMats(item, source):
	return num_items(item) > get_world_size() ** 2 * get_cost(source)[item] * 2

def belowTarget(goal, items):
	res = False
	for item in items:
		if num_items(item) < goal:
			res = True
	return res
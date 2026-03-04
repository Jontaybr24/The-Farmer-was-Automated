import MegaFarms, Farms, Movement

def sortCactusRow():
	while not can_harvest():
		pass
	right = get_world_size()
	left = 0
	done = False
	while left < right and not done:
		done = True
		while get_pos_x() < right - 1:
			if measure() > measure(East):
				swap(East)
				done = False
			move(East)
		while get_pos_x() > left:
			if measure() < measure(West):
				swap(West)
				done = False
			move(West)
		right -= 1
		left += 1
	if num_drones() > 2:
		return
	else:
		MegaFarms.fForAllV(sortCactusCol)
		
def sortCactusCol():
	while not can_harvest():
		pass
	up = get_world_size()
	down = 0
	done = False
	while down < up and not done:
		done = True
		while get_pos_y() < up - 1:
			if measure() > measure(North):
				swap(North)
				done = False
			move(North)
		while get_pos_y() > down:
			if measure() < measure(South):
				swap(South)
				done = False
			move(South)
		up -= 1
		down += 1
	if num_drones() > 1:
		return
	else:
		harvest()
while num_items(Items.Cactus) < 1000000000:
	MegaFarms.harvestCrop(Farms.Cactus, sortCactusRow)
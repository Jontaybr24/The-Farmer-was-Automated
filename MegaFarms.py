import Movement, Farms, Pumpkins
def fForAll(f):
	drones = []
	if get_pos_x() > 0:
		Movement.moveTo((0, 0))
	def row():
		f()
	for _ in range(get_world_size()):
		d = spawn_drone(row)
		if d:
			drones.append(d)
			move(North)
		else:
			f()
	return drones

def fForAllV(f):
	drones = []
	if get_pos_y() > 0:
		Movement.moveTo((0, 0))
	def row():
		f()
	for _ in range(get_world_size()):
		d = spawn_drone(row)
		if d:
			drones.append(d)
			move(East)
		else:
			f()
	return drones

def default():
	do_a_flip()
	for _ in range(get_world_size()):
		while not can_harvest():
			if get_water() < .75:
				use_item(Items.Water)
		type = get_entity_type()
		harvest()
		plant(type)
		move(East)

def fetch(pos):
	def fetchMini():
		#change_hat(Hats.Cactus_Hat)
		Movement.moveTo(pos)
		harvest()
	if not spawn_drone(fetchMini):
		fetchMini()

def tillRow():
	for _ in range(get_world_size()):
		if can_harvest():
			harvest()
		if get_ground_type() == Grounds.Grassland:
			till()
		move(East)

def prepareGround():
	clear()
	fForAll(tillRow)

def harvestCrop(crop, secondPass = default, single = False):
	clear()
	def harvestRow():
		for _ in range(get_world_size()):
			if can_harvest():
				harvest()
			crop()
			move(East)
		if single and num_drones() > 1:
			return
		secondPass()
	fForAll(harvestRow)
	while num_drones() > 1:
		print("Waiting for drones")
	
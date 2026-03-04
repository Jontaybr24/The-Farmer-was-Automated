import Fill, Movement, MegaFarms, Farms

def Sunflower():
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Sunflower)
	if get_pos_x() == 0 and get_pos_y() == get_world_size() - 1:
		while num_drones() > 1:
			pet_the_piggy()
			do_a_flip()
			print("Collection in porgress")

def countRow():
	petals = {}
	harvest()
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Sunflower)
	while not can_harvest() or get_entity_type() != Entities.Sunflower:
		if get_water() < .75:
			use_item(Items.Water)
	count = measure()
	pos = (get_pos_x(), get_pos_y())
	if count not in petals:
		petals[count] = [pos]
	else:
		petals[count].append(pos)
	while get_pos_x() < get_world_size() - 1:
		move(East)
		harvest()
		if get_ground_type() == Grounds.Grassland:
			till()
		plant(Entities.Sunflower)
		while not can_harvest() or get_entity_type() != Entities.Sunflower:
			if get_water() < .75:
				use_item(Items.Water)
		count = measure()
		pos = (get_pos_x(), get_pos_y())
		if count not in petals:
			petals[count] = [pos]
		else:
			petals[count].append(pos)
	return petals

def checkPetals():
	change_hat(Hats.Wizard_Hat)
	Movement.moveTo((0, 0))
	petals = {}
	harvest()
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Sunflower)
	while not can_harvest() or get_entity_type() != Entities.Sunflower:
		if get_water() < .75:
			use_item(Items.Water)
	#if measure() == 15:
	#	harvest()
	#	Farms.Sunflower()
	count = measure()
	pos = (get_pos_x(), get_pos_y())
	if count not in petals:
		petals[count] = [pos]
	else:
		petals[count].append(pos)
	drones = []
	while get_pos_y() < get_world_size() - 1:
		drones.append(spawn_drone(countRow))
		move(North)
		harvest()
		Farms.Sunflower()
	checklist = []
	petals = countRow()
	for drone in drones:
		checklist.append(wait_for(drone))
	for petalDict in checklist:
		for petalCount in petalDict:
			if petalCount in petals:
				petals[petalCount] += petalDict[petalCount]
			else:
				petals[petalCount] = petalDict[petalCount]
	while petals:
		targets = petals.pop(max(petals))
		mine = targets.pop()
		while targets:
			MegaFarms.fetch(targets.pop())
			if not Movement.moveTowards(mine):
				harvest()
				if targets:
					mine = targets.pop()
		while Movement.moveTowards(mine):
			pass
		harvest()

def get_power():
	while num_drones() > 1:
		pass
	move(North)
	checkPetals()
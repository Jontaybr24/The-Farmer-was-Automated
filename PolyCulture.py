import Movement, MegaFarms, Math, Farms

def beginPolCul(target):
	#set_world_size(5)
	#set_execution_speed(.75)
	MegaFarms.prepareGround()
	while num_drones() > 1:
		do_a_flip()
	Movement.moveTo((0, 0))
	def plantCompanion():
		companions = []
		plants = [Entities.Bush, Entities.Carrot, Entities.Grass, Entities.Tree]
		while Math.belowTarget(target, (Items.Hay, Items.Wood, Items.Carrot)):
			start_time = get_time()
			while companions == []:
				i = random() * len(plants) // 1
				while Movement.nextMove(True) and get_entity_type() != None:
					pass
				#plant(plants[i])
				Farms.Wood()
				companions.append((None, (get_pos_x(), get_pos_y())))
				companions.append(get_companion())
			planting = True
			while planting:
				crop, pos = companions[-1]
				Movement.moveTo(pos)
				if get_entity_type() == None:
					plant(crop)
					companions.append(get_companion())
				else:
					if get_time() - start_time > 5:
						planting = False
					else:
						while Movement.nextMove(True) and get_entity_type() != None:
							pass
						plant(crop)
						companions.append(get_companion())
			while companions:
				next = companions.pop(0)
				_, pos = next
				Movement.moveTo(pos)
				while not can_harvest() and get_entity_type() != None:
					if get_water() < .75:
						use_item(Items.Water)
					use_item(Items.Fertilizer)
				harvest()
	MegaFarms.fForAll(plantCompanion)

def getPlants():
	hay, wood, carrots = (num_items(Items.Hay), num_items(Items.Wood), num_items(Items.Carrot))
	lowest = min([hay, wood, carrots])
	if lowest == hay:
		return Entities.Grass
	elif lowest == wood:
		return Entities.Tree
	else:
		return Entities.Carrot

def water():
	#change_hat(Hats.Golden_Cactus_Hat)
	while Movement.nextMove(True) and num_items(Items.Power) > 0:
		while get_water() < .75:
			use_item(Items.Water)

def newPolyCul():
	#change_hat(Hats.Wizard_Hat)
	companions = {}
	while Movement.nextMove(True) and num_items(Items.Power) > 0:
		if can_harvest():
			harvest()
		if get_ground_type() == Grounds.Grassland:
			till()
		my_pos = (get_pos_x(), get_pos_y())
		if my_pos in companions:
			crop, old = companions.pop(my_pos)
			plant(crop)
			MegaFarms.fetch(old)
		else:
			#plant(getPlants())
			Farms.Wood()
		if get_entity_type() != None:	
			res = get_companion()
			if res:
				crop, pos = res
				companions[pos] = (crop, my_pos)
	
def manyPolyCul():
	Movement.moveTo((0, 0))
	count = 0
	while count < 8:
		if can_harvest():
			harvest()
		plant(getPlants())
		count += 1
		if get_pos_y() % 8:
			spawn_drone(water)
		spawn_drone(newPolyCul)
		for _ in range(4):
			move(North)
	while num_drones() > 1:
		water()

import Movement
def defaultPass():
	followProtocol()
	spawn_drone(defaultPass)
	while Movement.nextMove():
		followProtocol()

def followProtocol():	
	while not can_harvest():
		do_a_flip()
	crop = get_entity_type()
	harvest()
	if get_water() < .9:
		use_item(Items.Water)
	if crop:
		plant(crop)
def plantStep(crop):
	if can_harvest():
		harvest()
	if get_water() < 0.9:
		use_item(Items.Water)
	crop()

def Plot(crop, secondPass = defaultPass):
	Movement.moveTo((0, 0))
	while num_drones() > 4:
		print("Waiting for drones")
	spawn_drone(secondPass)		
	plantStep(crop)
	while Movement.nextMove():
		plantStep(crop)

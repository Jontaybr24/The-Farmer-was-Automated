import Movement, Farms
def plantPumpkin():
	if can_harvest():
		harvest()
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Pumpkin)
	
def first():
	plantPumpkin()
	while Movement.nextMoveFirst():
		plantPumpkin()
	
def second():
	plantPumpkin()
	while Movement.nextMoveSecond():
		plantPumpkin()
	
def third():
	plantPumpkin()
	while Movement.nextMoveThird():
		plantPumpkin()
	
def fourth():
	plantPumpkin()
	while Movement.nextMoveFourth():
		plantPumpkin()
	
def firstReplace():
	Farms.ReplaceDead()
	while Movement.nextMoveFirst():
		Farms.ReplaceDead()
	
def secondReplace():
	Farms.ReplaceDead()
	while Movement.nextMoveSecond():
		Farms.ReplaceDead()
	
def thirdReplace():
	Farms.ReplaceDead()
	while Movement.nextMoveThird():
		Farms.ReplaceDead()
	
def fourthReplace():
	Farms.ReplaceDead()
	while Movement.nextMoveFourth():
		Farms.ReplaceDead()

def quarterPumpkin():
	half = get_world_size() / 2
	Movement.moveTo((0, 0))
	spawn_drone(first)
	Movement.moveTo((half, 0))
	spawn_drone(second)
	Movement.moveTo((0, half))
	spawn_drone(third)
	Movement.moveTo((half, half))
	wait_for(spawn_drone(fourth))

def quarterReplacement():
	half = get_world_size() / 2
	Movement.moveTo((0, 0))
	spawn_drone(firstReplace)
	Movement.moveTo((half, 0))
	spawn_drone(secondReplace)
	Movement.moveTo((0, half))
	spawn_drone(thirdReplace)
	Movement.moveTo((half, half))
	wait_for(spawn_drone(fourthReplace))

def betterPumpkinQuarter():
	while num_drones() > 1:
		print("Waiting for drones")
	quarterPumpkin()
	quarterReplacement()
	harvest()

def betterMerge():
	for _ in range(get_world_size()):
		while get_entity_type() != Entities.Dead_Pumpkin and not can_harvest():
			do_a_flip() 
		Farms.ReplaceDead()
		move(East)
	if num_drones() > 1:
		return
	quick_print(num_drones())
	harvest()
	
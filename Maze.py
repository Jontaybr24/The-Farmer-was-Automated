import Movement, Math, Wardrobe
def buildMaze():
	if get_entity_type() != Entities.Bush:
		if can_harvest():
			harvest()
		till()
		plant(Entities.Bush)
		while not can_harvest():
			use_item(Items.Fertilizer)
	substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)

def betterSolve():
	Wardrobe.dress()
	start = get_time()
	while get_entity_type() != Entities.Hedge:
		if (get_time() - start) > 10:
			print("I finnaly fixed it")
			buildMaze()
	directions = [North, East, South, West]
	facing = 0
	while get_entity_type() != Entities.Treasure:
		while can_move(directions[facing]):
			if get_entity_type() != Entities.Hedge:
				return
			move(directions[facing])
			if can_move(directions[(facing - 1) % 4]):
				facing = (facing - 1) % 4
		if can_move(directions[(facing - 1) % 4]):
			facing = (facing - 1) % 4
		else: 
			facing = (facing + 1) % 4
	harvest()

def betterSolveMirror():
	Wardrobe.dress()
	start = get_time()
	while get_entity_type() != Entities.Hedge:
		if (get_time() - start) > 10:
			print("I finnaly fixed it")
			buildMaze()
	directions = [North, East, South, West]
	facing = 0
	while get_entity_type() != Entities.Treasure:
		while can_move(directions[facing]):
			if get_entity_type() != Entities.Hedge:
				return
			move(directions[facing])
			if can_move(directions[(facing + 1) % 4]):
				facing = (facing + 1) % 4
		if can_move(directions[(facing + 1) % 4]):
			facing = (facing + 1) % 4
		else: 
			facing = (facing - 1) % 4
	harvest()

def massSolve():
	clear()
	Movement.moveTo((0, 0))
	x = get_pos_x()
	y = get_pos_y()
	while x < get_world_size() - 1 and x < get_world_size() - 1:
		x = get_pos_x()
		y = get_pos_y()
		Movement.moveTo((x + 1, y + 1))
		if Math.isEven(y):
			spawn_drone(betterSolve)
		else:
			spawn_drone(betterSolveMirror)
	buildMaze()
	betterSolve()
			
		
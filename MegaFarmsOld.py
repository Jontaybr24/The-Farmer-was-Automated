import Farms, Movement, Math
def MegaFarm(crop):
	def planting():
		y = get_pos_y() + 2
		while not can_harvest():
			do_a_flip()
		harvest()
		till()
		plant(crop)
		while Movement.nextMoveSlice(y):
			if can_harvest():
				harvest()
			till()
			plant(crop)
	
	def up():
		while get_pos_y() < get_world_size() - 1:
			if Math.isEven(get_pos_y()) and can_harvest():
				spawn_drone(planting)
			move(North)
	def down():
		while get_pos_y() > 0:
			move(South)
	clear()
	set_world_size(14)
	count = 0
	while count < 10:
		up()
		down()
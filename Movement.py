import Math

def nextMove(loop = False):
	x, y = get_pos_x(), get_pos_y()
	end = get_world_size() - 1
	endpoint = (0, end)
	
	if (x, y) == endpoint:
		move(North)
		return loop
	if Math.isEven(y) and x < end:
		move(East)
	elif x > 0 and not Math.isEven(y):
		move(West)
	else:
		move(North)
	return True

def moveTowards(pos):
	x, y = pos
		
	if get_pos_x() < x:
		return move(East)
	elif get_pos_x() > x:
		return move(West)
	elif get_pos_y() < y:
		return move(North)
	elif get_pos_y() > y:
		return move(South)
	my_pos = (get_pos_x(), get_pos_y())
	if pos == my_pos:
		return False
	else:
		return True
	

def nextMoveDino():
	x, y = get_pos_x(), get_pos_y()
	end = get_world_size() - 1
	endpoint = (1, end)
	
	if (x, y) == endpoint:
		move(West)
		while get_pos_y() > 0:
			if not move(South):
				return False
		return True
	elif Math.isEven(y) and x < end:
		return move(East)
	elif x > 1 and not Math.isEven(y):
		return move(West)
	elif x == 0 and y == 0:		
		return move(East)
	return move(North)

def moveTo(pos):
	x, y = pos
	if x < 0 or x > get_world_size() - 1 or y < 0 or y > get_world_size() - 1:
		return
	while get_pos_x() < x and can_move(East):
		move(East)
	while get_pos_x() > x and can_move(West):
		move(West)
	while get_pos_y() < y and can_move(North):
		move(North)
	while get_pos_y() > y and can_move(South):
		move(South)

def nextMoveSlice(posY):
	x, y = get_pos_x(), get_pos_y()
	end = get_world_size() - 1
	endpoint = (0, posY)
	
	if (x, y) == endpoint:
		move(North)
		return False
	if Math.isEven(y) and x < end:
		move(East)
	elif x > 0 and not Math.isEven(y):
		move(West)
	else:
		move(North)
	return True

def nextMoveFirst():	
	x, y = get_pos_x(), get_pos_y()
	end = get_world_size() / 2 - 1
	endpoint = (end, end)
	
	if (x, y) == endpoint:
		move(North)
		return False
	if Math.isEven(y) and x < end:
		move(East)
	elif x > 0 and not Math.isEven(y):
		move(West)
	else:
		move(North)
	return True
	
def nextMoveSecond():	
	x, y = get_pos_x(), get_pos_y()
	half = get_world_size() / 2
	end = get_world_size() - 1
	endpoint = (end, half - 1)
	
	if (x, y) == endpoint:
		move(North)
		return False
	if Math.isEven(y) and x < end:
		move(East)
	elif x > half and not Math.isEven(y):
		move(West)
	else:
		move(North)
	return True

def nextMoveThird():	
	x, y = get_pos_x(), get_pos_y()
	half = get_world_size() / 2 - 1
	end = get_world_size() - 1
	endpoint = (half, end)
	
	if (x, y) == endpoint:
		move(North)
		return False
	if not Math.isEven(y) and x < half:
		move(East)
	elif x > 0 and Math.isEven(y):
		move(West)
	else:
		move(North)
	return True
	
def nextMoveFourth():	
	x, y = get_pos_x(), get_pos_y()
	half = get_world_size() / 2
	end = get_world_size() - 1
	endpoint = (end, end)
	
	if (x, y) == endpoint:
		move(North)
		return False
	if not Math.isEven(y) and x < end:
		move(East)
	elif x > half and Math.isEven(y):
		move(West)
	else:
		move(North)
	return True
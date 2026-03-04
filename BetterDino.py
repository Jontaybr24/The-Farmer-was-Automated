import Movement, Math

apple = None

def run():
	clear()
	Movement.moveTo((0, 0))
	change_hat(Hats.Dinosaur_Hat)
	global apple
	apple = measure()
	body = [(get_pos_x(), get_pos_y())]
	end = get_world_size() - 1
	endpoint = (0, end)
	
	def update_body():
		pos = (get_pos_x(), get_pos_y())
		if body[-1] == pos:
			return None
		body.append(pos)
		next = measure()
		if next:
			global apple
			apple = next
			return None
		return body.pop(0)	
			
	def move_tail():
		last = body[0]				
		while last != endpoint:		
			x, y = get_pos_x(), get_pos_y()
			res = None
			if x == 0 and y > 0:
				res = move(South)
			elif Math.isEven(y) and x < end:
				res = move(East)
			elif x > 1 and not Math.isEven(y):
				res = move(West)
			elif x == 0 and y == 0:		
				res = move(East)
			else:
				res = move(North)
			if not res:
				return True
			last = update_body()
		if get_pos_x() == 0:
			while Movement.moveTowards((0, 0)):
				update_body()
		return False
	
	def reset():
		while get_pos_y() < get_world_size() - 1:
			move(North)
			update_body()
		while get_pos_x() > 0:
			move(West)
			update_body()
		return move_tail()
			
	
	while len(body) < get_world_size() ** 2:
		global apple
		while apple[0] != 0 and (apple[1] >= get_pos_y() or (apple[1] == 0 and apple[0] > 0 and get_pos_y() == 0)) and not (get_pos_y() == get_world_size() - 1 and apple[0] > get_pos_x()):
			last = body[-1]
			while Movement.moveTowards(apple):
				if not update_body():
					break
			if last == (get_pos_x(), get_pos_y()):
				if not move(North):
					break
				update_body()
		if reset():
			break
	change_hat(Hats.Gold_Hat)
change_hat(Hats.Wizard_Hat)
run()
	

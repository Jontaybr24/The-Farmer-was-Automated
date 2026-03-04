import Math, Movement

def Hay():
	plant(Entities.Grass)

def Carrots():
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Carrot)
	
def Wood():
	yEven = Math.isEven(get_pos_y())
	xEven = Math.isEven(get_pos_x())
	if yEven:
		if xEven:
			plant(Entities.Tree)
		else:
			plant(Entities.Bush)
	else:
		if xEven:
			plant(Entities.Bush)
		else:
			plant(Entities.Tree)

def Cactus():
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Cactus)

def Pumpkin():
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Pumpkin)

def ReplaceDead():	
	while get_entity_type() == Entities.Dead_Pumpkin:
		harvest()
		plant(Entities.Pumpkin)
		while not can_harvest() and get_entity_type() != Entities.Dead_Pumpkin:
			use_item(Items.Fertilizer)

def MergePumpkins():
	ReplaceDead()
	while Movement.nextMove():
		ReplaceDead()

def Sunflower():
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Sunflower)
	
	
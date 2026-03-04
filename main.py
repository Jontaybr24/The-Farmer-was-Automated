import Fill, Farms, Math, Power, Maze, Pumpkins, MegaFarms, PolyCulture, Cactus
clear()
change_hat(Hats.The_Farmers_Remains)
target = 10000000000
while True:
	if num_items(Items.Power) < 100:
		while num_items(Items.Power) < 2000:
			Power.get_power()
	elif num_items(Items.Gold) < 100000000:
		Maze.massSolve()
	elif Math.belowTarget(target, (Items.Hay, Items.Wood, Items.Carrot)):
		PolyCulture.manyPolyCul()
	elif num_items(Items.Pumpkin) < target and Math.checkMats(Items.Carrot, Entities.Pumpkin):
		MegaFarms.harvestCrop(Farms.Pumpkin, Pumpkins.betterMerge)
	elif num_items(Items.Cactus) < target and Math.checkMats(Items.Pumpkin, Entities.Cactus):
		MegaFarms.harvestCrop(Farms.Cactus, Cactus.sortCactusRow)
		harvest()
import Movement
clear()
while num_items(Items.Bone) < 100000000:
	change_hat(Hats.Dinosaur_Hat)
	#pos = measure()
	#while Movement.moveTowards(pos):
	#	next = measure()
	#	if next:
	#		pos = next
	while Movement.nextMoveDino():
		pass
	change_hat(Hats.Wizard_Hat)
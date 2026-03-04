count = 1
while True:
	while count < 16:
		set_world_size(count)
		count += 1
	while count > 3:
		set_world_size(count)
		count -= 1
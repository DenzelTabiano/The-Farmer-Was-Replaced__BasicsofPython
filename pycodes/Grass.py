clear()
while True:
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			harvest()
			plant(Entities.Grass)
			move(North)
		move(East)
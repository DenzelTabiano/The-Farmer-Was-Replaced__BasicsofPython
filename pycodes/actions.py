def origin():
	x = get_pos_x()
	y = get_pos_y()
	for axY in range(y):
		move(South)
	for axX in range(x):
		move(West)
		
def pumpkinCheck():
	x = True
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if get_entity_type() == Entities.Pumpkin:
				x = True
				move(North)
			else:
				x = False
				move(North)
		move(East)
	return x

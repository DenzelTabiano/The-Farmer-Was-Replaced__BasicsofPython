import actions
clear()
x = True
worldLoop = (get_world_size() * get_world_size()) * 2
trackloop = 0
while True:
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			x = False
			if get_ground_type() != Grounds.Soil:
				till()
				plant(Entities.Pumpkin)
				move(North)
			else:
				if get_entity_type() == Entities.Dead_Pumpkin or get_entity_type() == None:
					plant(Entities.Pumpkin)
					move(North)
				else:
					move(North)
		trackloop += get_world_size()
		if trackloop % worldLoop == 0:
			actions.origin()
			if actions.pumpkinCheck() == True:
				harvest()
		move(East)

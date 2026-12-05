clear()
while True:
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if get_ground_type() != Grounds.Soil:
				till()
				plant(Entities.Carrot)
				move(North)
			elif can_harvest() == True or get_entity_type() == None:
				harvest()
				plant(Entities.Carrot)
				move(North)
			elif can_harvest() == False:
				move(North)
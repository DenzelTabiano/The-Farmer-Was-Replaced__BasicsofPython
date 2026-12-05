clear()
from sensors import isEven
from sensors import isOdd
while True:
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if isEven(x) == True:
				if isOdd(y) == True:
					if can_harvest() == True or get_entity_type() == None:
						harvest()
						plant(Entities.Tree)
						move(North)
					else:
						move(North)
				else:
					if can_harvest() == True or get_entity_type() == None:
						if tracker2.secondPrio() == Entities.Carrot:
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
						else:
							harvest()
							plant(tracker2.secondPrio())
							move(North)
			else:
				if isEven(y) == True:
					if can_harvest() == True or get_entity_type() == None:
						harvest()
						plant(Entities.Tree)
						move(North)
					else:
						move(North)
				else:
					if can_harvest() == True or get_entity_type() == None:
						if tracker2.secondPrio() == Entities.Carrot:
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
						else:
							harvest()
							plant(tracker2.secondPrio())
							move(North)
					else:
						move(North)
		move(East)
from sensors import isEven
from sensors import isOdd
clear()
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
					harvest()
					plant(Entities.Bush)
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
					harvest()
					plant(Entities.Bush)
					move(North)
		move(East)
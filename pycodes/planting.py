import tracker
import movement
from sensors import isEven
from sensors import isOdd

def plantUntil(Entity):
	targetHit = False
	target = 0
	while targetHit == False:
		for x in range(get_world_size()):
			for y in range(get_world_size()):
				if Entity == Entities.Grass:
					if can_harvest() == True or get_entity_type() == None:
						harvest()
						plant(Entities.Grass)
						move(North)
					else:
						movement.origin(get_pos_x(), get_pos_y())
				if Entity == Entities.Carrot:
					if get_ground_type() != Grounds.Soil:
						till()
						target -= get_world_size()
						move(North)
					elif can_harvest() == True or get_entity_type() == None:
						harvest()
						plant(Entities.Carrot)
						move(North)
				if Entity == Entities.Tree:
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
								harvest()
								plant(tracker.secPrio(tracker.prioCalc()))
								move(North)
							else:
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
								harvest()
								plant(tracker.secPrio(tracker.prioCalc()))
								move(North)
							else:
								move(North)
			if target < 2000:
				target += get_world_size()
				move(East)
			else:
				return 
				
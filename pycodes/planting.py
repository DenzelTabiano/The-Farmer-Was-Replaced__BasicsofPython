import tracker2
import actions
from sensors import isEven
from sensors import isOdd

def plantUntil(Entity):
	
	targetHit = False
	target = 0
	while targetHit == False:
		for x in range(get_world_size()):
			for y in range(get_world_size()):
				if Entity == Entities.Grass:
					harvest()
					plant(Entities.Grass)
					move(North)
				if Entity == Entities.Carrot:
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
					
					
			if target < 2000:
				target += get_world_size()
				move(East)
			else:
				return 
clear()
plantUntil(Entities.Tree)
plants = [Entities.Grass, Entities.Tree, Entities.Carrot, Entities.Pumpkin]
numplant = [num_items(Items.Hay), num_items(Items.Wood), num_items(Items.Carrot), num_items(Items.Pumpkin)]

def firstPrio():
	x = min(numplant)
	for i in range(len(numplant)):
		if x == numplant[i]:
			break
	return plants[i]

def secondPrio():
	firstprio = firstPrio()
	x = max(numplant)
	currentLowest = 0
	for i in range(len(numplant)):
		if plants[i] == firstprio:
			continue
		elif numplant[i] < x:
			currentLowest = numplant[i]
		else:
			continue
			
	for y in range(len(numplant)):
		if currentLowest == numplant[y]:
			break
	return plants[y]

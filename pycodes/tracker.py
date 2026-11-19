hay = num_items(Items.Hay)
wood = num_items(Items.Wood)
carrot = num_items(Items.Carrot)
availableCarrots = (hay + wood) // 4
#plants = [Items.Hay, Items.Wood, Items.Carrot]
#plantNum = [num_items(Items.Hay), num_items(Items.Wood), num_items(Items.Carrot)]

def prioCalc():
	if hay < wood or hay < carrot:
		return Entities.Grass
	elif wood < hay or wood < carrots:
		return Entities.Tree
	elif carrot < hay or carrot < wood:
		return Entities.Carrot

def secPrio(ent):
	if ent == Entities.Grass:
		if wood < carrots:
			return Entities.Bush
		elif wood > carrots:
			return Entities.Carrot
	elif ent == Entities.Carrot:
		if hay < wood:
			return Entities.Grass
		elif hay > wood:
			return Entities.Bush
	elif ent == Entities.Tree:
		if hay < carrot:
			return Entities.Bush
		elif hay > carrot:
			return Entities.Carrot
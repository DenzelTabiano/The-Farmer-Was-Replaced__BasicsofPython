def origin(posx, posy):
	for i in range(posx):
		move(West)
	for j in range(posy):
		move(South)
	print(i)
	print(j)
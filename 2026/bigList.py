


def simplify(positions):
	positions=sorted(positions)
	outPositions=[]
	current=list(positions[0])
	for i in range(len(positions)-1):
		b = positions[i+1]
		if current[1]>=b[0]:
			current[1]=max(current[1], b[1])
			continue
		outPositions.append(tuple(current))
		current=list(b)

	outPositions.append(tuple(current))
	return outPositions

# END IS EXCLUSIVE, like usual

positions=[(3, 100), (0, 1), (2, 3)]
print(positions, simplify(positions))
print(positions)





def simplify(spans):
	spans=sorted(spans)
	outPositions=[]
	current=list(spans.pop(0))
	for check in spans:
		if current[1]>check[0]:
			current[1]=max(current[1], check[1])
			continue
		outPositions.append(tuple(current))
		current=list(check)

	outPositions.append(tuple(current))
	return outPositions


def simplifyWithCount(spans):
	output=[]
	starts=sorted([pos[0] for pos in spans])
	ends=sorted([pos[1] for pos in spans])
	i,j=0,0
	count=0
	lastStart=None
	while i<len(starts) or j<len(ends):
		if j>=len(ends) or i<len(starts) and starts[i]<ends[j]:
			if lastStart is not None and starts[i]>lastStart:
				output.append((lastStart, starts[i], count))
			count+=1
			lastStart=starts[i]
			i+=1
		else:
			if lastStart<ends[j]:
				output.append((lastStart, ends[j], count))
			lastStart=ends[j]
			count-=1
			j+=1
	return output


# END IS EXCLUSIVE, like usual

positions=[(0, 2), (2, 3)]
print(positions, simplify(positions))

positions=[(0, 2), (2, 3), (1, 100)]
print(positions, simplify(positions))

positions=[(0, 2), (2, 3)]
print(positions, simplifyWithCount(positions))

positions=[(0, 2), (2, 3), (1, 100)]
print(positions, simplifyWithCount(positions))


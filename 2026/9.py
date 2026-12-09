#!/usr/bin/python3

# noinspection PyUnresolvedReferences
import math, re, sys, itertools, functools, copy, json, threading, random, heapq, time # list(itertools.permutations(range(4), 4)); itertools: product (like permutations with replacement.  repeat=N lets you use the same range multiple times), permutations, combinations, combinations_with_replacement. heapq.heappush(a, 3); d=copy.deepcopy(d)
# from fractions import Fraction; Fraction(1, 3)
# sort list in python3 with a comparator:  v.sort(key=functools.cmp_to_key(lambda a, b: -1 if (a, b) in g else 1 if (b, a) in g else 0))

# you CANNOT copy venv directories.  use this instead:  sudo apt install pypy3-venv && pypy3 -m venv .venv
# OR:  settings -> python -> interpreter -> add new -> /usr/bin/pypy3 -> add new -> virtual environment .venv based on pypy3
# sudo apt install python3-dev pypy3-dev pypy3-venv libopenblas-dev gfortran libgeos-dev && .venv/bin/pip install sortedcontainers astar z3-solver lmfit sympy shapely
sys.setrecursionlimit(100000)
# from sortedcontainers import SortedList #SortedList('bat') + 'cat'
# from astar import AStar #see astarExample.py
# from collections import defaultdict, deque, Counter
# from z3.z3 import * # s = Solver(); x = Real('x'); y = Real('y'); s.add([x <= 10, x >= 10]); print(s); MAYBE s.minimize(sum(params)); print(s.check()); if s.check()==z3.sat: print(int(str(s.model()[x]))) #Int is sometimes slow, but also sometimes Real doesn't give you what you want
# from sympy import * # x,y=symbols('x y'); print(solve([x <= 10, x >= 10]))
# import lmfit # try z3 or sympy first please
# from shapely import Polygon #print(Polygon([(0,0),(1,0),(1,1)]).area)
# from testtemplate import *

data1='''
'''.strip('\n').splitlines()
data2='''
'''.strip('\n').splitlines()
data3='''
'''.strip('\n').splitlines()
data4='''
'''.strip('\n').splitlines()

data=data3
# import fileinput # data=[a.strip('\n') for a in fileinput.input()]

# data = [int(line) for line in data]; H=len(data)
# data = [[int(column) for column in re.findall('-?\d+', line)] for line in data]; W,H=len(data[0]),len(data)
# data = [[int(column) for column in line] for line in data]; W,H=len(data[0]),len(data)
# data = [[int(column) for column in line.split(',')] for line in data]; W,H=len(data[0]),len(data)
data = [[column for column in line] for line in data]; W,H=len(data[0]),len(data)
# python threads are not real:  thread=threading.Thread(target=lambda line: print(line), args=(line)); thread.start(); thread.join() # does not run in parallel on separate cores


valid={}
valid['F']=[0, 1]
valid['7']=[1, 2]
valid['J']=[2, 3]
valid['L']=[3, 0]
valid['-']=[2, 0]
valid['|']=[3, 1]


def decode(dir, pos):
	dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
	newY,newX=pos[0]+dy,pos[1]+dx
	if newX<0 or newX>=W or newY<0 or newY>=H: return None
	ch=data[newY][newX]
	if ch=='#': return None
	if ch!='.' and (dir+2)%4 not in valid[ch]: return None
	return (newY, newX)


def findDirections(start):
	possibleDirections=set()
	setDirections=set()
	for dir in range(4):
		pos=decode(dir, start)
		if pos is None: continue
		ch=data[pos[0]][pos[1]]
		if ch=='.':
			possibleDirections.add(dir)
		else:
			setDirections.add(dir)
	return possibleDirections,setDirections

# for line in data:
changes=True
while changes:
	changes=False
	for y in range(H):
		for x in range(W):
			if data[y][x]!='.': continue
			possibleDirections,setDirections = findDirections((y, x))
			if len(setDirections|possibleDirections)==2:
				for ch, validValues in valid.items():
					if setDirections|possibleDirections != set(validValues): continue
					changes=True
					data[y][x]=ch
					break
			if len(setDirections)==2:
				for ch, validValues in valid.items():
					if setDirections != set(validValues): continue
					changes=True
					data[y][x]=ch
					break





totalCount=0
for y in range(H):
	for x in range(W):
		if data[y][x]!='#': totalCount+=1

# pos=[[{v for v in valid.items()} for i in range(W)] for j in range(H)]
for line in data:
	print(''.join(line))

def findLoopSize(start, ch):
	count=2
	previous=start
	# ch=data[start[0]][start[1]]
	first=decode(valid[ch][0], start)
	last=decode(valid[ch][1], start)
	if first is None or last is None:
		return 0
	# wow, uh, if we're starting on a dot, maybe go the other way ?
	if data[first[0]][first[1]]=='.':
		first,last=last,first

	pos=first
	# chStart=ch
	while pos!=last:
		ch=data[pos[0]][pos[1]]
		if ch=='.':
			return None
		if pos==start:
			sys.exit(0)
		save=pos
		pos=decode(valid[ch][0], save)
		if pos is None:
			sys.exit(0)
		if pos==previous:
			pos=decode(valid[ch][1], save)
			if pos is None:
				sys.exit(0)

		previous=save

		count+=1
	return count
print()
print()

# three states
def getGood(dir, pos):
	newPos=decode(dir, pos)
	if newPos is None: return False
	return None if data[newPos[0]][newPos[1]]=='.' else True


changes = True
while changes:
	changes = False
	for y in range(H):
		for x in range(W):
			if data[y][x] != '.': continue

			# good has three states, good, bad, and not defined yet, similar to possibleDirections and setDirections above
			good=[getGood(dir, (y, x)) for dir in range(4)]
			# possibleDirections,setDirections = findDirections((y, x))

			for ch, (dir1, dir2) in valid.items():
				loopSize = findLoopSize((y, x), ch)
				if loopSize is not None and loopSize<totalCount:
					if good[dir1] and good[dir2]:
						# shouldn't happen
						good[dir1]=good[dir2]=False
					elif good[dir2]:
						good[dir1]=False
					elif good[dir1]:
						good[dir2]=False
			goods=set()
			bads=set()
			for dir in range(4):
				if good[dir]: goods.add(dir)
				if good[dir]==False: bads.add(dir)
			if len(goods)==2:
				for ch, (dir1, dir2) in valid.items():
					if dir1 in goods and dir2 in goods:
						data[y][x]=ch
						changes=True
						break
			if len(bads)==2:
				for ch, (dir1, dir2) in valid.items():
					if dir1 not in bads and dir2 not in bads:
						data[y][x]=ch
						changes=True
						break


# changes=True
# while changes:
# 	changes=False
# 	for y in range(H):
# 		for x in range(W):
# 			if data[y][x]!='.': continue
# 			valids=[]
# 			for ch, (dir1, dir2) in valid.items():
# 				pos=decode(dir1, (y, x))
# 				if pos is None: continue
# 				pos=decode(dir2, (y, x))
# 				if pos is None: continue
# 				good=True
# 				for dir3 in range(4):
# 					if dir3==dir1 or dir3==dir2: continue
# 					pos=decode(dir3, (y, x))
# 					if pos is not None and data[pos[0]][pos[1]]!='.':
# 						good=False
# 						break
# 				if not good: continue
#
# 				# data[y][x]=ch
#
# 				loopSize=findLoopSize((y, x), ch)
# 				# print(y, x, ch, loopSize)
# 				if loopSize is None or loopSize==totalCount:
# 					valids.append(ch)
# 			# if len(valids)==2:
# 			# 	for ch in valids:
# 			# 		data[y][x]=ch
# 			# 		print(findLoopSize(y, x))
# 			# 	print()
# 			# 	# print(valids, data[y][x])
# 			# 	# for dir in range(4):
# 			# 	# 	pos=decode(dir, y, x)
# 			# 	# 	print(pos, 'N' if pos is None else data[pos[0]][pos[1]])
# 			# 	print()
# 			if len(valids)==0:
# 				print('hmmm 0 valid')
# 			if len(valids)==1:
# 				print('found', y, x)
# 				data[y][x]=valids[0]
# 				changes=True
# 			else:
# 				# data[y][x]='.'
# 				pass

for line in data:
	print(''.join(line))
ans=0
for y in range(H):
	for x in range(W):
		ch=data[y][x]
		if ch=='|': b=2
		elif ch=='-': b=3
		elif ch=='F': b=5
		elif ch=='7': b=7
		elif ch=='L': b=11
		elif ch=='J': b=13
		else: continue
		ans+=b*(x*1000+y+1)
print(ans)


# def ff(y, x, visited, color):
# 	if (y,x) in visited: return
# 	visited.add((y, x))
# 	ch=data[y][x]
# 	if ch=='#': return
# 	if ch=='.':
# 		# if color!=(y,x):
# 		# 	colors[y][x]=color
# 		return
# 	colors[y][x]=color
# 	same[color]={color}
# 	colorSet.add(color)
# 	for dir in range(4):
# 		if dir not in valid[ch]: continue
# 		dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
# 		newX,newY=x+dx,y+dy
# 		if newX<0 or newX>=W or newY<0 or newY>=H: continue
# 		ff(newY, newX, visited, color)
#
#
# visited=set()
# for y in range(H):
# 	for x in range(W):
# 		ff(y, x, visited, (y, x))

# TESTING=0
# valids=list(valid.items())
# random.shuffle(valids)
# ######################
# valids=[('7', {1, 2}), ('F', {0, 1}), ('J', {2, 3}), ('|', {3, 1}), ('L', {3, 0}), ('-', {2, 0})]
# print(valids)
#
# def _(level):
# 	global same, colorCount
# 	# if len(dots)<=3:
# 	# 	print(len(dots))
# 	if colorCount==0:
# 		print('success', colorCount)
# 		return True
# 	if colorCount>=len(dots)+TESTING+1:
# 		return False
#
# 	# print(sorted(dots[:], key=lambda dot: checkDot(dot)))
# 	# print([checkDot(x) for x in sorted(dots[:], key=lambda dot: checkDot(dot))])
# 	# if level==1:
# 	# 	for line in data:
# 	# 		print(''.join(line))
# 	# 	sys.exit(0)
#
# 	# random.shuffle(dots)
# 	for (y, x) in dots[:]:
# 	# for (y, x) in sorted(dots, key=lambda dot: checkDot(dot)):
# 		dots.remove((y, x))
# 		dot=(y, x)
# 		possibleDirections,setDirections = findDirections(dot, False)
# 		# directions=list(setDirections if len(setDirections)==2 else possibleDirections|setDirections)
# 		for ch, (dir1, dir2) in valids:
# 			ch1,color1=decode(dir1, y, x)
# 			if ch1 is None: continue
# 			ch2,color2=decode(dir2, y, x)
# 			if ch2 is None: continue
#
# 			if color1 is None and color2 is None: continue
# 			if not {dir1, dir2} >= setDirections: continue
#
# 			if color1 is not None and color2 is not None:
# 				if (color1 in same[color2] or color2 in same[color1]) and colorCount>=2+TESTING: continue
# 				colorCount-=1
# 				if colorCount==0:
# 					print(y, x)
# 				originalSame=copy.deepcopy(same)
# 				same[color1]|=same[color2]
# 				for c in same[color1]:
# 					same[c]=same[color1]
#
#
# 			originalColor=colors[y][x]
# 			colors[y][x]=color1 if color1 is not None else color2
#
# 			data[y][x]=ch
#
# 			# for dir in range(4):
# 			# 	dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
# 			# 	newX,newY=x+dx,y+dy
# 			# 	if newX<0 or newX>=W or newY<0 or newY>=H: continue
# 			# 	ch=data[newY][newX]
# 			# 	if ch!='.': continue
# 			# 	dot=(newY, newX)
# 			# 	checkDotValue[dot]=checkDot(dot)
# 			# 	findDirectionsValue[dot]=findDirections(dot)
#
# 			if _(level+1): return True
#
# 			if color1 is not None and color2 is not None:
# 				same=originalSame
# 				colorCount+=1
# 			colors[y][x]=originalColor
# 		dots.append((y, x))
# 		data[y][x]='.'
# 		# dot=(y, x)
# 		# checkDotValue[dot]=checkDot(dot)
# 		# findDirectionsValue[dot]=findDirections(dot)
# 		# for dir in range(4):
# 		# 	dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
# 		# 	newX,newY=x+dx,y+dy
# 		# 	if newX<0 or newX>=W or newY<0 or newY>=H: continue
# 		# 	ch=data[newY][newX]
# 		# 	if ch!='.': continue
# 		# 	dot=(newY, newX)
# 		# 	checkDotValue[dot]=checkDot(dot)
# 		# 	findDirectionsValue[dot]=findDirections(dot)
# 	return False
# for line in data:
# 	print(''.join(line))
# for line in colors:
# 	print('\t'.join([str(c[0]*H+c[1]) if c is not None else 'NN' for c in line]))
# if not _(0):
# 	print('failure')
#
# for line in data:
# 	print(''.join(line))
# ans=0
# for y in range(H):
# 	for x in range(W):
# 		ch=data[y][x]
# 		if ch=='|': b=2
# 		elif ch=='-': b=3
# 		elif ch=='F': b=5
# 		elif ch=='7': b=7
# 		elif ch=='L': b=11
# 		elif ch=='J': b=13
# 		else: continue
# 		ans+=b*(x*1000+y+1)
# print(ans)

# valid={}
# valid['F']=set([2, 3])
# valid['7']=set([3, 0])
# valid['J']=set([0, 1])
# valid['L']=set([1, 2])
# valid['-']=set([0, 2])
# valid['|']=set([1, 3])
#
# # for line in data:
# changes=True
# while changes:
# 	changes=False
# 	for y in range(H):
# 		for x in range(W):
# 			if data[y][x]!='.': continue
# 			possibleDirections=set()
# 			setDirections=set()
# 			for dir in range(4):
# 				dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
# 				newX,newY=x+dx,y+dy
# 				if newX<0 or newX>=W or newY<0 or newY>=H: continue
# 				ch=data[newY][newX]
# 				if ch=='#': continue
# 				if ch!='.' and dir not in valid[ch]: continue
# 				if ch=='.':
# 					possibleDirections.add(dir)
# 				else:
# 					setDirections.add(dir)
# 			if len(setDirections|possibleDirections)==2:
# 				for key, validValues in valid.items():
# 					if set([(dir+2)%4 for dir in setDirections|possibleDirections]) == validValues:
# 						changes=True
# 						data[y][x]=key
# 						break
# 			if len(setDirections)==2:
# 				for key, validValues in valid.items():
# 					if set([(dir+2)%4 for dir in setDirections]) == validValues:
# 						changes=True
# 						data[y][x]=key
# 						break
# for line in data:
# 	print(''.join(line))
# ans=0
# for y in range(H):
# 	for x in range(W):
# 		ch=data[y][x]
# 		if ch=='|': b=2
# 		elif ch=='-': b=3
# 		elif ch=='F': b=5
# 		elif ch=='7': b=7
# 		elif ch=='L': b=11
# 		elif ch=='J': b=13
# 		else: continue
# 		ans+=b*(x*1000+y+1)
# print(ans)


# dir = (dir+4)%4
# dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir] # clockwise, starting right
# dir = 1 if dy==1 else 3 if dx==0 else 0 if dx==1 else 2 # clockwise, starting right
# dir = 'rdlu'.find(d.lower()) # clockwise, starting right
# dir = ['right', 'down', 'left', 'up'].index(d.lower()) # clockwise, starting right
# dir = '>v<^'.find(d.lower()) # clockwise, starting right

# data = [[column for column in line] for line in data]
# for j in range(H):
# 	for i in range(W):
# 		for dy in range(-1, 2):
# 			for dx in range(-1, 2):
# 				# if dx==0 and dy==0: continue
# 				if abs(dx)+abs(dy)!=1: continue
#
# 				newY,newX=j+dy,i+dx
# 				if newY<0 or newY>=H or newX<0 or newX>=W: continue
#
# for line in data: print(''.join(line))

# bfs simple queue (sorting slows things down some, you can remove sort if costs go up by the same every round)
# for j in range(H):
# 	for i in range(W):
# 		if data[j][i]=='S': startY,startX=j,i
# 		if data[j][i]=='E': endY,endX=j,i
# positions = [(0, (startY, startX))]
# endPoint = (endY, endX)
# costs={}
# while len(positions) > 0:
# 	# print(len(positions))
# 	newPositions = []
# 	for (cost, point) in sorted(positions): # remove sorted here if cost goes up by the same every round
# 		(y, x) = point
#
# 		costKey = point
# 		if costKey in costs and cost >= costs[costKey]: continue # change >= here to > if you need to analyze ties
# 		costs[costKey] = cost
#
# 		for dy in range(-1, 2):
# 			for dx in range(-1, 2):
# 				# if dx==0 and dy==0: continue
# 				if abs(dx)+abs(dy) != 1: continue
# 				ny,nx = y+dy,x+dx
# 				if ny < 0 or ny >= H or nx < 0 or nx >= W: continue
# 				if data[ny][nx] == '#': continue
#
# 				newCost = cost + 1
# 				newPoint = (ny, nx)
#
# 				if newPoint == endPoint:
# 					print(newCost)
# 					sys.exit(0)
#
# 				newPositions.append((newCost, newPoint))
# 	positions=newPositions
# print(costs[(endY, endX)])


# bfs with a heap (fast sorting)
# for j in range(H):
# 	for i in range(W):
# 		if data[j][i]=='S': startY,startX=j,i
# 		if data[j][i]=='E': endY,endX=j,i
# positions = [(0, (startY, startX))]
# endPoint = (endY, endX)
# costs={}
# while len(positions) > 0:
# 	(cost, point) = heapq.heappop(positions)
# 	(y, x) = point
#
# 	costKey = point
# 	if costKey in costs and cost >= costs[costKey]:
# 		continue
# 	costs[costKey] = cost
#
# 	for dy in range(-1, 2):
# 		for dx in range(-1, 2):
# 			# if dx==0 and dy==0: continue
# 			if abs(dx)+abs(dy)!=1: continue
# 			ny,nx = y+dy,x+dx
# 			if ny < 0 or ny >= H or nx < 0 or nx >= W: continue
# 			if data[ny][nx] == '#': continue
#
# 			newCost = cost+1
# 			newPoint = (ny, nx)
#
# 			if newPoint==endPoint:
# 				print(newCost)
# 				sys.exit(0)
#
# 			costKey = newPoint
# 			if costKey in costs and newCost >= costs[costKey]: continue
#
# 			heapq.heappush(positions, (newCost, newPoint))
# print(costs[(endY, endX)])

# flood fill does NOT work when want a breadth first (minimum cost, that sort of thing)
# for j in range(H):
# 	for i in range(W):
# 		if data[j][i]=='S': startY,startX=j,i
# 		if data[j][i]=='E': endY,endX=j,i
# visited=set()
# def ff(point):
# 	(y, x) = point
# 	if (y, x) in visited: return 0
# 	visited.add((y, x))
#
# 	answer=1
# 	for dy in range(-1, 2):
# 		for dx in range(-1, 2):
# 			# if dx==0 and dy==0: continue
# 			if abs(dx)+abs(dy)!=1: continue
# 			ny,nx = y+dy,x+dx
# 			if ny < 0 or ny >= H or nx < 0 or nx >= W: continue
# 			if data[ny][nx] == '#': continue
#
# 			newPoint = (ny, nx)
# 			answer+=ff(newPoint)
# 	return answer
#
# print(ff((startY, startX), ))


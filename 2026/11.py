#!/usr/bin/python3

# noinspection PyUnresolvedReferences
import math, re, sys, itertools, functools, copy, json, threading, random, heapq, time # list(itertools.permutations(range(4), 4)); itertools: product (like permutations with replacement.  repeat=N lets you use the same range multiple times), permutations, combinations, combinations_with_replacement. heapq.heappush(a, 3); d=copy.deepcopy(d)
# from fractions import Fraction; Fraction(1, 3)
# sort list in python3 with a comparator:  v.sort(key=functools.cmp_to_key(lambda a, b: -1 if (a, b) in g else 1 if (b, a) in g else 0))

# you CANNOT copy venv directories.  use this instead:  sudo apt install pypy3-venv && pypy3 -m venv .venv
# OR:  settings -> python -> interpreter -> add new -> /usr/bin/pypy3 -> add new -> virtual environment .venv based on pypy3
# sudo apt install python3-dev pypy3-dev pypy3-venv libopenblas-dev gfortran libgeos-dev && .venv/bin/pip install sortedcontainers z3-solver lmfit sympy shapely
sys.setrecursionlimit(100000)
# from sortedcontainers import SortedList #SortedList('bat') + 'cat'
# for an astar example, see 2026/10.py
# from collections import defaultdict, deque, Counter
# from z3.z3 import * # s = Solver(); x = Real('x'); y = Real('y'); s.add([x <= 10, x >= 10]); print(s); MAYBE s.minimize(sum(params)); print(s.check()); if s.check()==z3.sat: print(int(str(s.model()[x]))) #Int is sometimes slow, but also sometimes Real doesn't give you what you want
# from sympy import * # x,y=symbols('x y'); print(solve([x <= 10, x >= 10]))
# import lmfit # try z3 or sympy first please
# from shapely import Polygon #print(Polygon([(0,0),(1,0),(1,1)]).area)
# from testtemplate import *

def simplify(spans):
	# positions=sorted(positions)
	output=[]
	starts=sorted([pos[0] for pos in spans])
	print('sorted')
	ends=sorted([pos[1] for pos in spans])
	print('sorted')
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

def intersection(a, b):
	a,b=min(a,b),max(a,b)
	return (max(a[0], b[0]), min(a[1], b[1])) if b[0]<a[1] else None

data2 = '''
'''.strip('\n').splitlines()
data1 = '''
'''.strip('\n').splitlines()

data3 = '''
'''.strip('\n').splitlines()
data4 = '''
'''.strip('\n').splitlines()

data = data2
# import fileinput # data = [a.strip('\n') for a in fileinput.input()]

# data = [int(line) for line in data]; H = len(data)
# data = [[int(column) for column in re.findall('-?\d+', line)] for line in data]; W, H = len(data[0]), len(data)
# data = [[int(column) for column in line] for line in data]; W, H = len(data[0]), len(data)
data = [[column for column in line.split(' ')] for line in data]; W, H = len(data[0]), len(data)
# data = [[column for column in line] for line in data]; W, H = len(data[0]), len(data)
# python threads are not real:  thread=threading.Thread(target=lambda line: print(line), args=(line)); thread.start(); thread.join() # does not run in parallel on separate cores

def modifySpan(span, accValue, multiplier):
	if multiplier==-1:
		return (accValue-span[1]+1, accValue-span[0]+1)
	else:
		return (accValue+span[0], accValue+span[1])
def undoModifySpan(span, accValue, multiplier):
	return modifySpan(span, -multiplier*accValue, multiplier)

data=list(enumerate(data))

acc= {2026}
for i, line in reversed(data[-len(data)//2:]):
	print(i, line)
	if len(line)==5:
		if line[2]=='acc':
			acc={acc-int(line[4]) for acc in acc}
		else:
			acc={int(line[2])-acc for acc in acc}
	else:
		if line[7]=='>':
			check = lambda x: x>int(line[8])
		else:
			check = lambda x: x<int(line[8])

		if line[2]=='acc':
			newList={acc-int(line[4]) for acc in acc if check(acc-int(line[4]))}
		else:
			newList={int(line[2])-acc for acc in acc if check(int(line[2])-acc)}
		acc={acc for acc in acc if not check(acc)} | newList
	print('  ', len(acc))
accFromEnd=acc
print(len(accFromEnd))
MIN=-1000000000000000000
MAX=1000000000000000000
acc=[(0, 1, (MIN, MAX))]
# acc=[(0, 1, (422, 423))]

for i, line in data[:len(data)//2]:
	print(i, line)
	if len(line)==5:
		if line[2]=='acc':
			newList=[]
			for (accValue, multiplier, span) in acc:
				span = modifySpan(span, int(line[4]), 1)
				newList.append((accValue+int(line[4]), multiplier, span))
			acc=newList
		else:
			newList=[]
			for (accValue, multiplier, span) in acc:
				span = modifySpan(span, int(line[2]), -1)
				newList.append((int(line[2])-accValue, -multiplier, span))
			acc=newList
	else:
		check = (int(line[8])+1, MAX) if line[7]=='>' else (MIN, int(line[8]))
		notCheck = (int(line[8]), MAX) if line[7]=='<' else (MIN, int(line[8])+1)

		if line[2]=='acc':
			newList=[]
			for (accValue, multiplier, span) in acc:
				# newSpan = intersection(span, undoModifySpan(check, accValue, multiplier))
				newSpan = intersection(span, check)
				if newSpan is not None:
					newSpan = modifySpan(newSpan, int(line[4]), 1)
					newList.append((accValue+int(line[4]), multiplier, newSpan))
				# newSpan = intersection(span, undoModifySpan(notCheck, accValue, multiplier))
				newSpan = intersection(span, notCheck)
				if newSpan is not None:
					newList.append((accValue, multiplier, newSpan))
			acc=newList
		else:
			newList=[]
			for (accValue, multiplier, span) in acc:
				# newSpan = intersection(span, undoModifySpan(check, accValue, multiplier))
				newSpan = intersection(span, check)
				if newSpan is not None:
					newSpan = modifySpan(newSpan, int(line[2]), -1)
					newList.append((int(line[2])-accValue, -multiplier, newSpan))
				# newSpan = intersection(span, undoModifySpan(notCheck, accValue, multiplier))
				newSpan = intersection(span, notCheck)
				if newSpan is not None:
					newList.append((accValue, multiplier, newSpan))
			acc=newList
	print('  ', len(acc))
	# print('  ', acc)
print(len(acc))
# answer=set()
answer=0

print(len(acc), len(accFromEnd))

accFromEnd=list(sorted(accFromEnd))

spans=simplify([span for (accValue, multiplier, span) in acc])

i,j=0,0
while i<len(spans) and j<len(accFromEnd):
	span=spans[i]
	end=accFromEnd[j]
	if end<span[0]:
		j+=1
		continue
	if end>=span[1]:
		i+=1
		continue
	answer+=span[2]
	j+=1


print()
print(answer)



# acc=2026
# for line in data:
# 	if len(line)==5:
# 		if line[2]=='acc':
# 			acc+=int(line[4])
# 		else:
# 			acc=int(line[2])-acc
# 	else:
# 		if line[7]=='>':
# 			valid=acc>int(line[8])
# 		else:
# 			valid=acc<int(line[8])
# 		if valid:
# 			if line[2]=='acc':
# 				acc+=int(line[4])
# 			else:
# 				acc=int(line[2])-acc
# print(acc)




# dir = (dir+4) % 4
# dy, dx = [(0, 1), (1, 0), (0, -1), (-1, 0)][dir] # clockwise, starting right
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
# 				if abs(dx) + abs(dy) != 1: continue
#
# 				newY, newX = j + dy, i + dx
# 				if newY<0 or newY>=H or newX<0 or newX>=W: continue
#
# for line in data: print(''.join(line))

# bfs simple queue (sorting slows things down some, you can remove sort if costs go up by the same every round)
# for j in range(H):
# 	for i in range(W):
# 		if data[j][i]=='S': start = (j, i)
# 		if data[j][i]=='E': end = (j, i)
# positions = [(0, start)]
# costs = {}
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
# 				if abs(dx) + abs(dy) != 1: continue
# 				ny, nx = y + dy, x + dx
# 				if ny < 0 or ny >= H or nx < 0 or nx >= W: continue
# 				if data[ny][nx] == '#': continue
#
# 				newCost = cost + 1
# 				new = (ny, nx)
#
# 				if new == end:
# 					print(newCost)
# 					sys.exit(0)
#
# 				newPositions.append((newCost, new))
# 	positions = newPositions
# print(costs[end])


# bfs with a heap (fast sorting)
# for j in range(H):
# 	for i in range(W):
# 		if data[j][i]=='S': start = (j, i)
# 		if data[j][i]=='E': end = (j, i)
# positions = [(0, start)]
# costs = {}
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
# 			if abs(dx) + abs(dy)!=1: continue
# 			ny, nx = y + dy, x + dx
# 			if ny < 0 or ny >= H or nx < 0 or nx >= W: continue
# 			if data[ny][nx] == '#': continue
#
# 			newCost = cost + 1
# 			new = (ny, nx)
#
# 			if new==end:
# 				print(newCost)
# 				sys.exit(0)
#
# 			costKey = new
# 			if costKey in costs and newCost >= costs[costKey]: continue
#
# 			heapq.heappush(positions, (newCost, new))
# print(costs[end])

# flood fill does NOT work when want a breadth first (minimum cost, that sort of thing)
# for j in range(H):
# 	for i in range(W):
# 		if data[j][i]=='S': start = (j, i)
# 		if data[j][i]=='E': end = (j, i)
# visited = set()
# def ff(point):
# 	(y, x) = point
# 	if (y, x) in visited: return 0
# 	visited.add((y, x))
#
# 	answer = 1
# 	for dy in range(-1, 2):
# 		for dx in range(-1, 2):
# 			# if dx==0 and dy==0: continue
# 			if abs(dx) + abs(dy)!=1: continue
# 			ny, nx = y + dy, x + dx
# 			if ny < 0 or ny >= H or nx < 0 or nx >= W: continue
# 			if data[ny][nx] == '#': continue
#
# 			new = (ny, nx)
# 			answer += ff(new)
# 	return answer
#
# print(ff(start, ))

# astar
# for j in range(H):
# 	for i in range(W):
# 		if data[j][i]=='S': start=(j, i)
# 		if data[j][i]=='E': end=(j, i)
#
# distance = [[None for i in range(W)] for j in range(H)]
# distance[end[0]][end[1]] = 0
# changes = True
# # bfs
# while changes:
# 	changes = False
# 	for y in range(H):
# 		for x in range(W):
# 			if distance[y][x] is None: continue
# 			for dy in range(-1, 2):
# 				for dx in range(-1, 2):
# 					# if dx==0 and dy==0: continue
# 					if abs(dx) + abs(dy)!=1: continue
# 					ny, nx = y + dy, x + dx
# 					if ny < 0 or ny >= H or nx < 0 or nx >= W: continue
# 					if data[ny][nx] == '#': continue
# 					if distance[ny][nx] is not None: continue
# 					distance[ny][nx]=distance[y][x] + 1
# 					changes = True
# heuristic=lambda pos: distance[pos[0]][pos[1]]
# heap = [(heuristic(start), 0, start)]
# best = {start: 0}
# while heap:
# 	score, dist, pos = heapq.heappop(heap)
#
# 	if dist > best[pos]: continue
#
# 	if pos==end:
# 		print(dist)
# 		break
#
# 	for dy in range(-1, 2):
# 		for dx in range(-1, 2):
# 			# if dx==0 and dy==0: continue
# 			if abs(dx) + abs(dy)!=1: continue
# 			ny, nx = pos[0] + dy, pos[1] + dx
#
# 			if ny < 0 or ny >= H or nx < 0 or nx >= W: continue
# 			if data[ny][nx] == '#': continue
#
# 			new = (ny, nx)
# 			newDist = dist + 1
#
# 			if newDist >= best.get(new, math.inf): continue
#
# 			best[new] = newDist
# 			heapq.heappush(heap, (newDist + heuristic(new), newDist, new))
#
# if not heap:
# 	print('failure')

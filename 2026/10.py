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

data=data2
# import fileinput # data=[a.strip('\n') for a in fileinput.input()]

# data = [int(line) for line in data]; H=len(data)
# data = [[int(column) for column in re.findall('-?\d+', line)] for line in data]; W,H=len(data[0]),len(data)
# data = [[int(column) for column in line] for line in data]; W,H=len(data[0]),len(data)
# data = [[int(column) for column in line.split(',')] for line in data]; W,H=len(data[0]),len(data)
# data = [[column for column in line] for line in data]; W,H=len(data[0]),len(data)
# python threads are not real:  thread=threading.Thread(target=lambda line: print(line), args=(line)); thread.start(); thread.join() # does not run in parallel on separate cores

map=[]
answer=1
for i, line in enumerate(data):
	if line!='':
		map.append(line)
		if i<len(data)-1:
			continue
	map = [[column for column in line] for line in map]; W,H=len(map[0]),len(map)
	robots=[]
	shelters=[]
	for y in range(H):
		for x in range(W):
			if map[y][x]=='@':
				robots.append((y, x))
				map[y][x]='.'
			if map[y][x]=='S':
				shelters.append((y, x))
				map[y][x]='.'


	distance=[[None for i in range(W)] for j in range(H)]
	for shelter in shelters:
		distance[shelter[0]][shelter[1]]=0
	changes=True
	while changes:
		changes=False
		for y in range(H):
			for x in range(W):
				if distance[y][x] is None: continue
				for dir in range(4):
					dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
					newY,newX=y+dy,x+dx
					if map[newY][newX]!='.' or distance[newY][newX] is not None: continue
					distance[newY][newX]=distance[y][x]+1
					changes=True

	current={max(distance[robot[0]][robot[1]] for robot in robots): [(0, tuple(robots))]}
	visited=set()
	shelters=tuple(shelters)

	# for row in distance:
	# 	print('\t'.join([str(r) for r in row]))

	# next={}
	astarPosition=0
	done=False
	while not done:
		# print(len(current), len(visited))

		astarPosition=0
		while astarPosition not in current or len(current[astarPosition])==0:
			astarPosition+=1

		(count, s)=current[astarPosition].pop(0)
		if s in visited: continue
		visited.add(s)
		for dir in range(4):
			heuristic=-1
			dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
			robots=list(s)
			for robotNum, robot in enumerate(s):
				newY,newX=robot[0]+dy,robot[1]+dx
				if map[newY][newX]!='.':
					newY,newX=robot[0],robot[1]
				# heuristic=max(heuristic, distance[newY][newX])
				heuristic=max(heuristic, distance[newY][newX])
				robots[robotNum]=(newY, newX)
			tupleRobots=tuple(robots)
			if tupleRobots == shelters:
				print('found a', count+1, astarPosition+1)
				answer *= count+1
				done=True
				break
			if tupleRobots in visited: continue
			# visited.add(tupleRobots)
			if heuristic+count not in current:
				current[heuristic+count]=[]
			current[heuristic+count].append((count+1, tupleRobots))


		count+=1

	map=[]
print(answer)

# map=[]
# answer=1
# for i, line in enumerate(data):
# 	if line!='':
# 		map.append(line)
# 		if i<len(data)-1:
# 			continue
# 	map = [[column for column in line] for line in map]; W,H=len(map[0]),len(map)
# 	robots=[]
# 	shelter=set()
# 	print(map, W, H)
# 	for y in range(H):
# 		for x in range(W):
# 			if map[y][x]=='@':
# 				robots.append((y, x))
# 				map[y][x]='.'
# 			if map[y][x]=='S':
# 				shelter.add((y, x))
# 				map[y][x]='.'
# 	current=[robots]
# 	visited=set()
# 	count=0
# 	while len(current)>0:
# 		next=[]
# 		print(len(current))
# 		done=0
# 		for s in current:
# 			done=0
# 			for robotNum, robot in enumerate(s):
# 				if robot in shelter:
# 					done+=1
# 					print(done, 'done')
# 					continue
# 				for dir in range(4):
# 					dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
# 					newY,newX=robot[0]+dy,robot[1]+dx
# 					if newY<0 or newY>=H or newX<0 or newX>=W: continue
# 					if map[newY][newX]!='.': continue
# 					robots=s.copy()
# 					robots[robotNum]=(newY, newX)
# 					if tuple(robots) in visited: continue
# 					visited.add(tuple(robots))
# 					next.append(robots)
# 				break
# 			if done==len(robots):
# 				break
# 		if done==len(robots):
# 			answer*=count
# 			print('done', count)
# 			break
# 		count+=1
# 		current=next
# 	map=[]
# print(answer)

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


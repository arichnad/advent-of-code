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

d={}
# data=data1; d[1]=(11,20); d[2]=(10, 22); d[3]=(12, 20)
data=data2; d[1]=(47,30); d[2]=(29,59); d[3]=(56,35)
# import fileinput # data=[a.strip('\n') for a in fileinput.input()]

# data = [int(line) for line in data]; H=len(data)
data = [[int(column) for column in re.findall('\d+', line)] for line in data]; W,H=len(data[0]),len(data)
# data = [[int(column) for column in line] for line in data]; W,H=len(data[0]),len(data)
# data = [[int(column) for column in line.split(',')] for line in data]; W,H=len(data[0]),len(data)
# data = [[column for column in line] for line in data]; W,H=len(data[0]),len(data)
# python threads are not real:  thread=threading.Thread(target=lambda line: print(line), args=(line)); thread.start(); thread.join() # does not run in parallel on separate cores

c={}

for line in data:
	a=line.pop(0)
	for b in line:
		if a not in c:
			c[a]=[]
		c[a].append(b)
		if b not in c:
			c[b]=[]
		c[b].append(a)

for i in c.keys():
	if len(c[i])==4:
		start=i
		break


# d[start]=(0, 0)
# e.add((0, 0))
total=len(c.keys())
print(len(c.keys()))
f={}
# f[start]=len(c[start])

e=set()
for z in d.keys():
	e.add(d[z])
	f[z]=len(c[z])

p={}
for start in c.keys():
	visited=set()
	currentList=[start]
	newList=[]
	dist=1
	while len(currentList)>0:
		for current in currentList:
			for b in c[current]:
				if b in visited: continue
				visited.add(b)
				p[(start, b)]=dist
				newList.append(b)
		currentList=newList
		newList=[]
		dist+=1
# print(p)


maxDistance=-1
for start in c.keys():
	for b in c.keys():
		if start==b: continue
		if p[(start, b)]>maxDistance:
			maxDistance=p[(start, b)]
point=set()
for start in c.keys():
	for b in c.keys():
		if start==b: continue
		if p[(start, b)]==maxDistance:
			point.add((min(start, b), max(start, b)))
point=list(point)
print(point)
for z in c.keys():
	good=True
	for curPoint in point:
		if p[(curPoint[0], z)]!=maxDistance//2 or p[(curPoint[1], z)]!=maxDistance//2:
			good=False
			break
	if good:
		center=z
		print(z)
corners=set([point[0][0], point[0][1], point[1][0], point[1][1]])



def check(b, newX, newY):
	for z in d.keys():
		if abs(newX-d[z][0]) + abs(newY-d[z][1]) > p[(b, z)]:
			return False
	return True
h=0
def _():
	# for a in sorted(f.keys(), key=lambda x: f[x], reverse=True):
	for a in random.sample(list(f.keys()), len(f.keys())):
		(x, y) = d[a]
		# for b in sorted(c[a], key=lambda x: len(c[x]), reverse=True):
		for b in random.sample(c[a], len(c[a])):
			if b in d:
				continue
			# for dir in range(4):
			for dir in random.sample(range(4), 4):
				dx,dy = [(1,0),(0,1),(-1,0),(0,-1)][dir]
				newX,newY = x+dx,y+dy
				if (newX, newY) in e or not check(b, newX, newY):
					continue

				if b==2026:
					print(b, (newX, newY))
					continue

				d[b]=(newX, newY)
				e.add((newX, newY))
				f[a]-=1
				f[b]=len(c[b])-1
				global h, total
				h+=1
				if b in corners or b==2026:
					print(b, newX, newY)
					if b in corners: corners.remove(b)
				if h>=10000:
					print(len(e))
					h=0
				_()
				e.remove((newX, newY))
				del d[b]
				f[a]+=1
				del f[b]

_()








# c={}
#
# for line in data:
# 	a=line.pop(0)
# 	for b in line:
# 		if a not in c:
# 			c[a]=[]
# 		c[a].append(b)
# 		if b not in c:
# 			c[b]=[]
# 		c[b].append(a)
#
# for i in c.keys():
# 	if len(c[i])==4:
# 		start=i
# 		break
#
#
# # d[start]=(0, 0)
# # e.add((0, 0))
# total=len(c.keys())
# print(len(c.keys()))
# f={}
# # f[start]=len(c[start])
#
# p={}
# for start in c.keys():
# 	visited=set()
# 	currentList=[start]
# 	newList=[]
# 	dist=1
# 	while len(currentList)>0:
# 		for current in currentList:
# 			for b in c[current]:
# 				if b in visited: continue
# 				visited.add(b)
# 				p[(start, b)]=dist
# 				newList.append(b)
# 		currentList=newList
# 		newList=[]
# 		dist+=1
# # print(p)
#
#
# maxDistance=-1
# for start in c.keys():
# 	for b in c.keys():
# 		if start==b: continue
# 		if p[(start, b)]>maxDistance:
# 			maxDistance=p[(start, b)]
# point=set()
# for start in c.keys():
# 	for b in c.keys():
# 		if start==b: continue
# 		if p[(start, b)]==maxDistance:
# 			point.add((min(start, b), max(start, b)))
# print(point)
# for d in c.keys():
# 	good=True
# 	for curPoint in point:
# 		if p[(curPoint[0], d)]!=maxDistance//2 or p[(curPoint[1], d)]!=maxDistance//2:
# 			good=False
# 			break
# 	if good:
# 		print(d)
# 		break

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


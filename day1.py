import heapq

def multiply3(file):
	d = {}
	with open(file) as f:
		for x in f:
			if x in d:
				d.update({x: d[x] + 1})
			else:
				d[x] = 1
	
	top_3 = heapq.nsmallest(3, d, key=d.get)
	return int(top_3[0]) * int(top_3[1]) * int(top_3[2])

print(multiply3("day1test.txt"))
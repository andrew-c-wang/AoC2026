def travel(file):
	f = open(file)
	path = f.read()

	point = 0
	prevletter = 0
	currletter = 0
	for letter in path:
		match letter:
			case "r":
				currletter = 0
			case "o":
				currletter = 1
			case "y":
				currletter = 2
			case "g":
				currletter = 3
			case "b":
				currletter = 4
			case "v":
				currletter = 5
		if currletter - prevletter <= 0:
			point += 6
		point += currletter - prevletter
		prevletter = currletter
	print(point)

travel('./day2test.txt')

def part2(file):
	f = open(file)
	path = f.read()
	return len(path)*6 - 5

print(part2('./day2test.txt'))
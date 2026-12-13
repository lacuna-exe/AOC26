# TODO: Based on "program" that dictates where the robot should travel to, go down the list of beacons and determine the total distance traveled. Starting at a red waypoint, count what distance the program would cause the robot to travel.
program: list[str] = list(input("Insert the program here:"))
current = 0
distance = 0
print(program)
with open(
    "/Users/lacuna/Documents/AOC2026Git/AOC26/day2/day2sample.txt", "r"
) as waypoints_parse:
    contents: list[str] = list(waypoints_parse.read())
    print(contents)
print(program[0])
while contents[0] != "r":
    contents.pop(0)
    print("Removed non-r")
print(contents)
contents.pop(0)
while True:
    try:
        if contents[0] == program[0]:
            print("ran")
            distance += 1
            print(f"Matched Program & Contents: {program[0]} {contents[0]}")
            program.pop(0)
            contents.pop(0)
        else:
            distance += 1
            print(f" Unmatched Program & Contents: {program[0]} {contents[0]}")
            contents.pop(0)
    except IndexError:
        print(distance)
        break

# obbvbobbvb
# in given waypoint map
# proceed until current program char
# make sure to record steps(distance it takes to get there)
# continue down the program

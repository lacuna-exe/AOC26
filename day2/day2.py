# TODO: Based on "program" that dictates where the robot should travel to, go down the list of beacons and determine the total distance traveled. Starting at a red waypoint, count what distance the program would cause the robot to travel.
with open(
    "/Users/lacuna/Documents/AOC2026Git/AOC26/day2/day2input.txt", "r"
) as waypoints_parse1:
    program: list[str] = list(waypoints_parse1.read())

current = 0
distance = 0

with open(
    "/Users/lacuna/Documents/AOC2026Git/AOC26/day2/day2sample.txt", "r"
) as waypoints_parse:
    contentsu: list[str] = list(waypoints_parse.read())
    contents = contentsu * 10000
while contents[0] != "r":
    contents.pop(0)
print(contents)
contents.pop(0)
while True:
    try:
        if contents[0] == program[0]:
            distance += 1
            program.pop(0)
            contents.pop(0)
        else:
            distance += 1
            contents.pop(0)
    except IndexError:
        print(distance)
        break
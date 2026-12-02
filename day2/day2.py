# TODO: Based on "program" that dictates where the robot should travel to, go down the list of beacons and determine the total distance traveled. Starting at a red waypoint, count what distance the program would cause the robot to travel.
program = "obbvb"
pglist = list(program)
print(pglist)

with open("/Users/lacuna/Documents/AOC2026Git/AOC26/day2/day2sample.txt", "r") as waypoints_parse:
    contents = waypoints_parse.read()
    print(contents)

for instruction in pglist:
    
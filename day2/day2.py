# TODO: Based on "program" that dictates where the robot should travel to, go down the list of beacons and determine the total distance traveled. Starting at a red waypoint, count what distance the program would cause the robot to travel.
program = "obbvb"

with open("lacuna-exe/AOC26/day2/day2sample.txt", "r") as waypoints_parse:
    contents = waypoints_parse.read()
    print(contents)


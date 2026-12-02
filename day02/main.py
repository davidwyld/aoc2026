import sys

def main(filename):

    with open(filename, "r") as f:
        instructions = f.read()

    print(f"{instructions=}")

    pattern = "roygbv"

    waypoints = pattern * 1000

    distance = 0
    position = 0

    for i, instruction in enumerate(instructions.strip("\n")):

        this_distance = 0
        while True:
            # move forward
            position += 1
            distance += 1
            this_distance += 1
            
            # if robot has arrived at instructed waypoint
            if waypoints[position] == instruction:
                break

        print(f"instruction {i+1}/{len(instructions)}: {instruction}; distance={this_distance}; cumultative {distance=}; {position=}")

    print(f"Total {distance=}")



if __name__ == "__main__":
    main(sys.argv[1])

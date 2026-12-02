import sys

def main(filename):

    with open(filename, "r") as f:
        original_instructions = f.read().strip("\n")

    print(f"{original_instructions=}")

    pattern = "roygbv"

    waypoints = pattern * 1000

    distance = 0
    position = 0
    instructions_rearranged = ""
    remaining_instructions = original_instructions

    while len(remaining_instructions) > 0:
        current_waypoint = waypoints[position]
        split_waypoints = pattern.split(current_waypoint)
        waypoint_priority = current_waypoint + split_waypoints[0][::-1] + split_waypoints[1][::-1]

        instruction = ''
        for w in waypoint_priority:
            # get next available instruction matching the priority waypoint
            if w not in remaining_instructions:
                pass
            else:
                instruction = w
                break
        if instruction == '':
            raise ValueError(f"Instruction not set, expected one of {pattern}, got {instruction=}")
                    
        instructions_rearranged += instruction # add the instruction to the record of used instructions
        remaining_instructions = remaining_instructions.replace(instruction, '', 1) # remove the used instruction
        
        next_position = waypoints.find(instruction, position+1)
        distance = distance + next_position - position
        position = next_position

    print(f"{instructions_rearranged=}")
    print(f"total {distance=}")


        

if __name__ == "__main__":
    main(sys.argv[1])

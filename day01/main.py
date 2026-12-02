import math
import sys

def main(filepath: str):

    with open(filepath, "r") as f:
        lines = f.readlines()

    numbers = [ int(line.strip("\n")) for line in lines ]

    count = {}

    for number in numbers:
        if number in count.keys():
            previous_count = count[number]
            new_count = previous_count + 1
            count.update({number: new_count})
        else:
            count.update({number: 1})

    sorted_count = {k: v for k, v in reversed(sorted(count.items(), key=lambda item: item[1]))}
    
    top_three = list(sorted_count)[:3]

    print(f"The most frequent three numbers were: {top_three} with counts of {count[top_three[0]]}, {count[top_three[1]]} and {count[top_three[2]]}")

    most_product = math.prod(top_three)

    print(f"Their product is: {most_product}")

    least_three = list(reversed(sorted_count))[:3]

    print(f"The least frequest three numbers were: {least_three} with counts of {count[least_three[0]]}, {count[least_three[1]]} and {count[least_three[2]]}")
    
    least_product = math.prod(least_three)

    print(f"Their product is: {least_product}")

    return most_product, least_product

if __name__ == "__main__":
    main(sys.argv[1])

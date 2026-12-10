count = 0

try:
    with open("story.txt", "r") as f:
        for line in f:
            if not line.startswith('T'):
                count += 1

    print("Number of lines:", count)

except FileNotFoundError:
    print("File not found!")
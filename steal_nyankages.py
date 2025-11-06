#!/usr/bin/env python3
import os

def check_for(package):
    with open("nyiffcheck/nyankages.txt") as packages:
        for line in packages:
            if package == line:
                return True
    return False

os.system("dpkg -l > temp.txt")
count = 0
with open("temp.txt") as raw:
    index = 0
    idk = raw.readlines()[index][0]
    print(idk)
    while idk != "+":
        print(idk)
        index += 1
        idk = raw.readlines()[index][0]
    for line in raw.readlines()[index:]:
        print(line)
        #package = line.split(" ")[1]
        if not check_for(package):
            os.system(f'echo "{package}" >> nyiffcheck/nyankages.txt')
            count += 1

print(f"added {count} packages")


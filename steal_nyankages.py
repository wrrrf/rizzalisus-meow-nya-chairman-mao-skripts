#!/usr/bin/env python3
import os

def check_for(package):
    with open("meow_packages.txt") as packages:
        for line in packages:
            if package == line:
                return True
    return False

os.system("dpkg -l > temp.txt")
count = 0
with open("temp.txt") as raw:
    for line in raw.readlines()[5:]:
        #print(line)
        package = line.split(" ")[2]
        print(package)
        if not check_for(package):
            os.system(f'echo "{package}" >> meow_packages.txt')
            count += 1

print(f"added {count} packages")


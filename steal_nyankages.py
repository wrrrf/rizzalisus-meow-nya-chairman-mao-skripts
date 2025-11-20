#!/usr/bin/env python3
import os

def check_for(package):
    with open("meow_packages.txt") as packages:
        for line in packages.readlines():
            current = line.replace("\n", "")
            if package == current:

                return True
    return False

def main():
    os.system("dpkg -l > temp.txt")
    count = 0
    with open("temp.txt") as raw:
        for line in raw.readlines()[5:]:
            #print(line)
            package = line.split(" ")[2]
            if not check_for(package):
                print(package)
                os.system(f'echo "{package}" >> meow_packages.txt')
                count += 1

    print(f"added {count} packages")

if __name__ == "__main__":
    main()


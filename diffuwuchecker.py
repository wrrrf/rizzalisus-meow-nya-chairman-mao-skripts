#!/usr/bin/env python3
import os

os.system("dpkg -l > temp.txt")

def check_for(package):
    with open("meow_packages.txt") as packages:
        for line in packages.readlines():
            line = line.replace('\n', "")
            #print(line, package)
            if package == line:
                return True
    return False

def diffcheck():
    with open("temp.txt") as sys_packages:
        for line in sys_packages.readlines()[5:]:
            package = line.split(" ")[2]
            if not check_for(package) and package[0:3] != "lib":
                print(line)

def main():
    print(check_for("neofetch"))
    diffcheck()

if __name__ == "__main__":
    main()

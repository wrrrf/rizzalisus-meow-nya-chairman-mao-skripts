#!/usr/bin/env python3
import os
import sys


os.system("dpkg -l > temp.txt")

ignored_prefixes = ["lib", "python3", "fonts"]

def check_for(package):
    with open("meow_packages.txt") as packages:
        for line in packages.readlines():
            line = line.replace('\n', "")
            #print(line, package)
            if package == line:
                return True
    return False

def has_ignored_prefix(package):
    for prefix in ignored_prefixes:
        if package[0:len(prefix)] == prefix:
            return True
    return False

def diffcheck():
    count = 0
    diff = 0
    with open("temp.txt") as sys_packages:
        for line in sys_packages.readlines()[5:]:
            count += 1
            package = line.split(" ")[2]
            if not check_for(package) and not has_ignored_prefix(package):
                diff += 1
                if len(sys.argv) >= 2 and sys.argv[1] == "-v":
                    print(line)
                else:
                    print(package)
    print(f"out of {count} packages {diff} were not recognized")

def main():
    diffcheck()

if __name__ == "__main__":
    main()

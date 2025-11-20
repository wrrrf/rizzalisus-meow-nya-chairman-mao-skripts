#!/usr/bin/env python3
import os
import subprocess

def main():
    display_mgr = subprocess.check_output("wmctrl -m", shell = True, text = True).split("\n")[0].split(": ")[1]
    if display_mgr == "GNOME Shell":
        os.system("gsettings set org.gnome.desktop.background picture-uri file://$HOME/rizzalisus-meow-nya-chairman-mao-skripts/\"pictures :3\"/mao.png")
    else:
        print("display manager {display_mgr} not recognized")

if __name__ == "__main__":
    main()

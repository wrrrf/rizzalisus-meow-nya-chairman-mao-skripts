#!/usr/bin/env python3
import os
import subprocess

def main():
    de = os.getenv("XDG_CURRENT_DESKTOP")
    if de == "ubuntu:GNOME":
        os.system("gsettings set org.gnome.desktop.background picture-uri file://$HOME/rizzalisus-meow-nya-chairman-mao-skripts/\"pictures :3\"/mao.png")
    else:
        os.system("gsettings set org.cinnamon.desktop.background picture-uri file://$HOME/rizzalisus-meow-nya-chairman-mao-skripts/\"pictures :3\"/mao.png")

if __name__ == "__main__":
    main()

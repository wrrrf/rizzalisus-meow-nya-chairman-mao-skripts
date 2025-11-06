#!/usr/bin/env python3
import os

os.system("sudo apt install libpam-pwquality.so")

os.system("cp ./configs/common-auth /etc/pam.d/common-auth") #common-auth
os.system("cp ./configs/common-password /etc/pam.d/common-password") #common-password
os.system("cp ./configs/limits.conf /etc/security/limits.conf") #limits.conf
os.system("cp ./configs/pwquality.conf /etc/security/pwquality.conf") #pwquality.conf
os.system("cp ./configs/faillock.conf /etc/security/faillock.conf") #faillock.conf

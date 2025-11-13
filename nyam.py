#!/usr/bin/env python3
import os

def main():
    os.system("sudo apt install libpam-pwquality.so")

    os.system("cp ./nyanfigs/common-auth /etc/pam.d/common-auth") #common-auth
    os.system("cp ./nyanfigs/common-password /etc/pam.d/common-password") #common-password
    os.system("cp ./nyanfigs/limits.conf /etc/security/limits.conf") #limits.conf
    os.system("cp ./nyanfigs/pwquality.conf /etc/security/pwquality.conf") #pwquality.conf
    os.system("cp ./nyanfigs/faillock.conf /etc/security/faillock.conf") #faillock.conf

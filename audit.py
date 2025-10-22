
#!/usr/bin/env python3

# ------- imports -----------------------------------
import os
import sys
import urllib.request
import re
from typing import List, Tuple
# ------- constants -----------------------------------
KNOWN_USER_SHELLS = ["sh", "bash", "zsh", "fish", "xonsh", "tcsh", "csh"]
ADMIN_GROUPS = ["sudo", "adm", "wheel"]


# ------- inputs -----------------------------------
global valid_user_list
valid_user_list = []

global admin_user_list
admin_user_list = ""


def read_readme(home: str) -> Tuple[List[str], List[str]]:
  url = ""
  with open(f"{home}/Desktop/README.desktop") as file:
    while line := file.readline():
      if line.startswith("Exec"):
        url = line.split("=xdg-open \"")[1].replace('"', '')
    
  with urllib.request.urlopen(url) as response:
    html = response.read().decode('utf-8')
    users = re.sub('/|<|>|"|\r', '', html.split("pre>")[1])

  print(users.split("Administrators:b"))
  admin_text, user_text = users.split("Administrators:b")[1].split("bAuthorized Users:b")


  admins = list(filter(lambda x: x != "", map(lambda x: x[1], filter(lambda x: x[0] % 3 ==0, enumerate(filter(lambda x: x != "" and x!="(you)", re.split(" |\n|\t", admin_text )))))))
  users = list(filter(lambda x: x != "", map(lambda x: x.strip(), user_text.split("\n")))) + admins
  return admins, users


# ------- main -----------------------------------
def main():
  global valid_user_list
  global admin_user_list
  #meow
  
  admin, users = read_readme(sys.argv[1])

  valid_user_list = users
  admin_user_list = ",".join(admin)
    
  confirmation = input("snapshotted? ")
  if confirmation != "y":
    return
  
  user_audit()
  group_audit()
  pwd_audit()
  return


# ------- group -----------------------------------
def group_audit():
  with open("/etc/group", "r") as file:
    groups = file.readlines()
  
  for i in range(len(groups)):
    group = groups[i]
    info = group.split(":")

    if info[0] in ADMIN_GROUPS:
      info[-1] = admin_user_list + "\n"
    if info[0] == "adm":
      info[-1] = "syslog," + info[-1]
    if info[0] == "root":
      info[-1] = "\n"
    if info[0] in valid_user_list:
      info[-1] = "\n"
    
    group = ":".join(info)
    groups[i] = group

  with open("/etc/group", "w") as file:
    file.writelines(groups)

  return
    

# ------- user -----------------------------------
def user_audit():  
  with open("/etc/passwd", "r") as file:
    passwd = file.readlines()
  
  for i in range(len(passwd)):
    user = passwd[i]
    info = user.split(":")
    if int(info[2]) in [0, 65534]:
        continue
    elif int(info[2]) < 1000:
      if info[-1].split("/")[-1].strip() in KNOWN_USER_SHELLS:
        user = "#" + user
        print(f"hidden user {info[0]} was removed")
    else:
      if info[0] not in valid_user_list:
        user = "#" + user
        print(f"unknown user {info[0]} was removed")
      else:
        if info[-1].split("/")[-1].strip() not in KNOWN_USER_SHELLS:
          info[-1] = "/bin/bash\n"
          user = ":".join(info)
          print(f"gave user {info[0]} a known shell")
    passwd[i] = user
  
  with open("/etc/passwd", "w") as file:
    file.writelines(passwd)

  return

# ------- password -----------------------------------
def pwd_audit():
  for uname in valid_user_list:
    os.system('echo "' + uname + ':GoodPassword1@3" | sudo chpasswd')
    os.system('chage -m 7 ' + uname)
    os.system('chage -M 15 ' + uname)
    os.system('chage -W 7 ' + uname)
    os.system('chage -I 5 ' + uname)
  return

main()




TO connect oracle in python with vscode

1. install vs code and vs cpp build tool
2. run cmd with admin then -->python -m pip install cx_Oracle --upgrade
3. write prog in vscode

import cx_Oracle

try:
   con=cx_Oracle.connect('user/pass@localhost/orclpdb or orcl')
   print("You're connected")
   
except cx_Oracle.Error as Error
   print(error)
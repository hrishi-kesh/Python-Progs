import cx_Oracle

try:
    con=cx_Oracle.connect('system/securecode@localhost/orcl')
    print("connected successfully")

except cx_Oracle.Error as Error:
    print(Error)
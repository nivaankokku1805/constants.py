import sqlite3

conn = sqlite3.connect('database.sqlite')

print("Opened database successfully")

conn.execute('''CREATE TABLE CLASS_21
             (SNO INT PRIMARY KEY NOT NULL,
             ROLL_NO INT NOT NULL,
             NAME TEXT NOT NULL,
             AGE INT NOT NULL,
             GENDER TEXT NOT NULL,
             EMAIL_ID TEXT NOT NULL,
             CONTACT_NO REAL NOT NULL);''')

print("Table created successfully")

conn.execute("INSERT INTO CLASS_21 (SNO,ROLL_NO,NAME,AGE,GENDER,EMAIL_ID,CONTACT_NO) \
      VALUES (1, 1, 'ALLEN',14,'MALE','allen@gmail.com',808090);")

conn.execute("INSERT INTO CLASS_21 (SNO,ROLL_NO,NAME,AGE,GENDER,EMAIL_ID,CONTACT_NO) \
        VALUES (2, 2, 'Aisha',14,'FEMALE','aisha@gmail.com',9080900);")

conn.execute("INSERT INTO CLASS_21 (SNO,ROLL_NO,NAME,AGE,GENDER,EMAIL_ID,CONTACT_NO) \
        VALUES (3, 3, 'Rohan',15,'MALE','rohan@gmail.com',9900900);")

conn.commit()
print("Records created successfully")

import pandas as pd
tables = pd.read_sql("""SELECT*
                     FROM SQLITE_MASTER
                     WHERE type='table';""", conn)

print(tables)

CLASS_21 = pd.read_sql("""SELECT*
                     FROM CLASS_21;""", conn)

print(CLASS_21.head())
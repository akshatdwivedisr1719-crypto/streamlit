import sqlite3

import streamlit as st

st.title("Welcome to SQLite")
db=st.text_input("Enter a database name")

if db:
    st.write(f'DATABASE : {db}')
    connection=sqlite3.connect(f'{db}.db')
    cursor=connection.cursor()

    def create():
        cursor.execute(f'''
    CREATE TABLE {db}(
    NAME VARCHAR(30) NOT NULL,
    AGE NUMERIC(3),
    CITY VARCHAR(30)
    )
    ''')
        connection.commit()
        st.title(f"Table {db} created\n\n\n")



    def insert(name,age,city):
        cursor.execute(f'''
    INSERT INTO {db}(NAME,AGE,CITY) VALUES(?,?,?)
    ''',(name,age,city))
        connection.commit()
        st.write(f"Values ({name,age,city}) inserted into table\n")


    def drop():
        cursor.execute(f'''
    DROP TABLE {db}
    ''')
        connection.commit()
        st.title(f"\n\nTable {db} DROPPED")


    def show():
        cursor.execute(f'''
        SELECT *FROM {db}
        ''')
        global rows
        rows=cursor.fetchall()
        st.write(f'\n{rows}\n')
        for row in rows:
            st.write(row)

    create()
    insert("Akshat",21,"Lucknow")
    show()
    insert("Akash",21,"Kanpur")
    show()
    insert("Ravi",21,"Noida")
    show()
    insert("Ravi",21,"Noida")
    show()
    insert("Ravi",21,"Noida")
    show()
    insert("Ravi",21,"Noida")
    show()
    insert("Ravi",21,"Noida")
    show()
    insert("Ravi",21,"Noida")
    show()
    insert("Ravi",21,"Noida")
    show()
    insert("Ravi",21,"Noida")
    show()
    drop()
    connection.close()
    st.write('--------------------------------------------------------------------------------------')

else:st.write("Did you enter database?")
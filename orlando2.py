import os
from database import con, cur
def create_user():
    os.system('clear')
    fname = input('enter your firstname: ')
    lname = input('enter your lastname: ')
    ide_num = input('enter your id_ number: ')
    emal = input('enter youe email: ')
    new_data ='''
        insert into user (firstname, lastname, ide_number, email)
        values('{fname}','{lname}', '{id_num}', '{email}')

    '''
    con.execute(new_data)
    con.commit()

    print("user has been created sucesfully!")
create_user()
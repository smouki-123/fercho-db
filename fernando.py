from database import con, cur

def create_user():
    new_data = ''' 
        INSERT INTO users (firstname, lastname, id_number, email)
        VALUES ('fernando', 'caicedo', '876', 'fer@gmail.com');
    '''
    cur.execute(new_data)
    con.commit()
    print('::: User has been created successfully! :::')

create_user()

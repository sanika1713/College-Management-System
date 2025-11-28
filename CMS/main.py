from admin import Admin
from teacher import Teacher
from student import Student
from guest import Guest 
from utils import encryptPassword, masked_input


def login(role):
    uname = input('Enter user name:')
    passw = encryptPassword(masked_input('Enter password:'))
    with open('project/Core python/users.txt','r') as fp:
        for line in fp:
                        # print(line)
            parts = line.strip().split(',')
            if(len(parts) == 3):
                file_uname, file_role, file_pass = [p.strip() for p in parts]

                if(uname == file_uname and role == file_role and passw == file_pass):
                    print('Login succesfull...')
                    return True
                    
                    
        print('Invalid credentials...')
        return False
    
    
    
ch = 0
while(ch!= '2'):
    print('''Please select option:
          1.login
          2.Exit''')
    ch = input('Enter your choice:')

    if(ch == '1'):
        ch = 0
        while(ch != '5'):
            print('''Login as:
                  1.Admin
                  2.Teacher
                  3.Student
                  4.Guest
                  5.Exit''')
            ch = input('Enter your choice:')
            
            if(ch == '1'):
                chk = login('admin')
                if(chk == True):
                    obj1 = Admin()

                    
            elif(ch == '2'):
                chk = login('teacher')
                if(chk == True):
                    obj2 = Teacher()

            elif(ch == '3'):
                chk = login('student')
                if(chk == True):
                    obj3 = Student()
        
            elif(ch == '4'):
                obj4 = Guest()

            elif(ch == '5'):
                print('Exiting...')
            else:
                print('Invalid choice')


    elif(ch == '2'):
        print('Thanks for choosing us...')
    else:
        print('Invalid choice...')
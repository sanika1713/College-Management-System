from managementSy import ManagementSy

class Admin:
    def __init__(self):
        ms1 = ManagementSy()
        ch = 0 
        while(ch != '15'):
            print('''Please select option:
                  1.Add Student
                  2.Add Teacher
                  3.Add Course
                  4.Register Student
                  5.Register Teacher
                  6.Update Student
                  7.Update Teacher
                  8.Update Course 
                  9.Delete Student
                  10.Delete Teacher
                  11.Delete Course
                  12.View All Students
                  13.View All Teachers
                  14.View All Courses
                  15.logout''')
            
            ch = input('Enter your choice:')
            if(ch == '1'):
                ms1.AddStudent()

            elif(ch == '2'):
                ms1.AddTeacher()
            
            elif(ch == '3'):
                ms1.AddCourse()

            elif(ch == '4'):
                ms1.registerStudent()

            elif(ch == '5'):
                ms1.registerTeacher()

            elif(ch == '6'):
                ms1.UpdStudent()

            elif(ch == '7'):
                ms1.UpdTeacher()
                
            elif(ch == '8'):
                ms1.UpdCourse()

            elif(ch == '9'):
                ms1.DelStudent()

            elif(ch == '10'):
                ms1.DelTeacher()

            elif(ch == '11'):
                ms1.DelCourse()

            elif(ch == '12'):
                ms1.ShowAllStudent()

            elif(ch == '13'):
                ms1.ShowAllTeacher()

            elif(ch == '14'):
                ms1.ShowAllCourse()

            elif(ch == '15'):
                print('Thank you choosing us...')

            else:
                print('Invalid Choice...')
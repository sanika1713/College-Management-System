from managementSy import ManagementSy

class Teacher:
    
    def __init__(self):
        t1 = ManagementSy()
        ch = 0
        while(ch != '4'):
            print('''Please select option:
                  1.View Assigned Courses
                  2.View Enrolled Students
                  3.Update Course Information
                  4.Logout''')
            ch = input('Enter your choice:')
            if(ch =='1'):
                t1.ViewAssignCourse()
            elif(ch == '2'):
                t1.EnrolledStu()
            elif(ch == '3'):
                t1.UpdCourseDetais()
            elif(ch == '4'):
                print('Exiting...')
            else:
                print('Invalid Choice...')
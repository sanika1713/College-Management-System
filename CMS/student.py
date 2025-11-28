from managementSy import ManagementSy
class Student:
    def __init__(self):
        s1 = ManagementSy()
        ch = 0
        while(ch != '5'):
            print('''Please select option:
                  1.View Available Courses
                  2.Enroll in course
                  3.View My Enrollment
                  4.Search Course by ID
                  5.Exit''')
            ch = input('Enter your choice:')
            if(ch =='1'):
                s1.ShowAllCourse()
            elif(ch == '2'):
                s1.Enroll()
            elif(ch == '3'):
                s1.GetCourse()
            elif(ch == '4'):
                s1.SearchCourse()
            elif(ch == '5'):
                print('Exiting...')
            else:
                print('Invalid Choice...')
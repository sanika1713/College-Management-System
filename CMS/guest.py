from managementSy import ManagementSy
class Guest:
    def __init__(self):
        g1 = ManagementSy()
        ch = 0
        while(ch != '3'):
            print('''Please select option:
                  1.View Available Courses
                  2.Search Course by ID
                  3.Exit''')
            ch = input('Enter your choice:')

            if(ch =='1'):
                g1.ShowAllCourse()
            elif(ch == '2'):
                g1.GetCourseByID()
            elif(ch == '3'):
                print('Thank you choosing us...')
            else:
                print('Invalid Choice...')
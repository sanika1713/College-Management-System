from tec import Tec
from stu import Stu
from cou import Cou
from tabulate import tabulate
from colorama import Style, init
from utils import masked_input, encryptPassword

init(autoreset=True)

BOLD = str(Style.BRIGHT) 
RESET = str(Style.NORMAL) 


class ManagementSy:
    try:

        def AddTeacher(self):
            id = input('Enter Teacher id:')
            nm = input('Enter Teacher name:')
            cou = input('Enter subject they teach:')
            sal = float(input('Enter salary:'))
            t1 = Tec(id, nm, cou, sal)
            tData = str(t1)
            with open('project/Core python/data/teacher.txt','a') as fp:
                fp.write(tData+'\n')
            print('Teacher added succesfully...')

        def UpdTeacher(self):
            Data = []
            id = input('Enter Teacher id:')
            chkId = False
            with open('project/Core python/data/teacher.txt','r') as fp:
                for eStr in fp:
                    eList = eStr.split(', ')
                    if(id == eList[0]):
                        chkId = True
                        chknm = input('Do you want to change name(y/n):')
                        if(chknm.lower() in ['y', 'yes']):
                            eList[1] = input('Enter new name:')
                        eStr = f'{eList[0]}, {eList[1]}, {eList[2]}, {eList[3]}'

                        chksubj = input('Do you want to change the subject(y/n):')
                        if(chksubj.lower() in ['y', 'yes']):
                            eList[2] = input('Enter new subject:')
                        eStr = f'{eList[0]}, {eList[1]}, {eList[2]}, {eList[3]}'

                        chksal = input('Do you want to change the salary(y/n):')
                        if(chksal.lower() in ['y', 'yes']):
                            eList[3] = input('Enter new salary:')
                        eStr = f'{eList[0]}, {eList[1]}, {eList[2]}, {eList[3]}'

                    Data.append(eStr)

            if(chkId):
                with open('project/Core python/data/teacher.txt','w') as fp:
                    for eStr in Data:
                        fp.write(eStr)
                print('Teacher updated successfully.')
            
            else:
                print(f'{id} teacher not found.')
                    

        def DelTeacher(self):
            Data = []
            id = input('Enter teacher ID:')
            chkId = False
            with open('project/Core python/data/teacher.txt','r') as fp:
                    for eStr in fp:
                        eList = eStr.split(', ')
                        if(id == eList[0]):
                            chkId = True
                        else:
                            Data.append(eStr)

            if(chkId):
                with open('project/Core python/data/teacher.txt','w') as fp:
                    for eStr in Data:
                        fp.write(eStr)
                print('Teacher deleted successfully.')
            
            else:
                print(f'{id} teacher not found')


        def ShowAllTeacher(self):
            table_data = []

            with open('project/Core python/data/teacher.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if len(parts) >= 3:
                        teacher_id = parts[0]
                        teacher_name = parts[1]
                        subject = parts[2]
                        table_data.append([teacher_id, teacher_name, subject])

            headers = [
                "{}Teacher ID{}".format(BOLD, RESET),
                "{}Teacher Name{}".format(BOLD, RESET),
                "{}Subject{}".format(BOLD, RESET),
            ]

            print(tabulate(table_data, headers=headers, tablefmt="grid"))


        ##get teacher by id
        def GetTeacher(self):
            id = input('Enter Teacher ID:')
            with open('project/Core python/data/teacher.txt','r') as fp:
                    for eStr in fp:
                        eList = eStr.split(', ')
                        if(id == eList[0]):
                            print(eStr)
                            break
                    else:
                        print('ID not found...')

        #Student method
        def chkCourseID(self,cid):
            with open('project/Core python/data/course.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if parts[0] == cid:  
                        return True
            return False


        def AddStudent(self):
            id = input('Enter student ID: ').strip()

            # Check duplicate ID
            with open('project/Core python/data/student.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if parts[0] == id:
                        print("Student ID already exists! Choose another.")
                        return

            nm = input('Enter student name: ').strip()
            cid = input('Enter course ID: ').strip()

            # Check valid course ID
            if not self.chkCourseID(cid):
                print('Invalid Course ID.')
                return

            # Save student with ONE course initially
            s1 = Stu(id, nm, cid)  
            sData = str(s1)

            with open('project/Core python/data/student.txt', 'a') as fp:
                fp.write(sData + '\n')

            print('Student added successfully...')


        def UpdStudent(self):
            Data = []
            id = input('Enter student ID:')
            chkId = False
            with open('project/Core python/data/student.txt','r') as fp:
                for eStr in fp:
                    eList = eStr.split(', ')
                    if(id == eList[0]):
                        chkId = True
                        chknm = input('Do you want to change student name(y/n):')
                        if(chknm.lower() in ['y', 'yes']):
                            eList[1] = input('Enter new name:')
                        eStr = f'{eList[0]}, {eList[1]}, {eList[2]}'

                        # chkcourse = input('Do you want to change student course(y/n):')
                        # if(chkcourse.lower() in ['y', 'yes']):
                        #     eList[2] = input('Enter new course:')
                        # eStr = f'{eList[0]}, {eList[1]}, {eList[2]}'

                        chkCid = input('Do you want to change the assigned course(y/n):')
                        if(chkCid.lower() in ['y','yes']):
                            eList[2] = input('Enter new course ID:')
                            eStr = f'{eList[0]}, {eList[1]}, {eList[2]}'
                    Data.append(eStr)

                if(chkId):
                    with open('project/Core python/data/student.txt','w') as fp:
                        for eStr in Data:
                            fp.write(eStr)
                    print('Student updated successfully.')

                else:
                    print(f'{id} student id not found.')

        def DelStudent(self):
            Data = []
            id = input('Enter student ID:')
            chkId = False
            with open('project/Core python/data/student.txt','r') as fp:
                    for eStr in fp:
                        eList = eStr.split(', ')
                        if(id == eList[0]):
                            chkId = True
                        else:
                            Data.append(eStr)

            if(chkId):
                with open('project/Core python/data/student.txt','w') as fp:
                    for eStr in Data:
                        fp.write(eStr)
                print('Student deleted successfully.')
            
            else:
                print(f'{id} student not found')

        
        def ShowAllStudent(self):
            table_data = []

            with open('project/Core python/data/student.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if len(parts) >= 3:
                        student_id = parts[0]
                        student_name = parts[1]
                        course_ids = parts[2]
                        table_data.append([student_id, student_name, course_ids])

            # Bold column headers
            headers = [
                "{}Student ID{}".format(BOLD, RESET),
                "{}Student Name{}".format(BOLD, RESET),
                "{}Course IDs{}".format(BOLD, RESET),
            ]

            print(tabulate(table_data, headers=headers, tablefmt="grid"))

            
        def chkTecID(self,tid):
            with open('project/Core python/data/teacher.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if parts[0] == tid:  
                        return True
            return False

        ##course
        def AddCourse(self):
            id = input('Enter Course ID:')
            nm = input('Enter Course ID:')
            detail = input('Enter Course detail:')
            tId = input('Enter Techer ID:')
            
            if not(self.chkTecID(tId)):
                print("Invalid Teacher ID. This teacher does not exist.")
                return 

            c1 = Cou(id, nm, detail,tId)
            cData = str(c1)
            with open('project/Core python/data/course.txt','a') as fp:
                fp.write(cData+'\n')
            print('course added successfuly.')

        def UpdCourse(self):
            Data = []
            id = input('Enter course ID:')
            chkId = False
            with open('project/Core python/data/course.txt','r') as fp:
                for eStr in fp:
                    eList = eStr.split(', ')
                    if(id == eList[0]):
                        chkId = True
                        chknm = input('Do you want to change course name(y/n):')
                        if(chknm.lower() in ['y', 'yes']):
                            eList[1] = input('Enter new course name:')
                        eStr = f'{eList[0]}, {eList[1]}, {eList[2]}, {eList[3]}'

                        chkdet = input('Do you want to change course details(y/n):')
                        if(chkdet.lower() in ['y', 'yes']):
                            eList[2] = input('Enter new course details:')
                        eStr = f'{eList[0]}, {eList[1]}, {eList[2]}, {eList[3]}'

                        chktec = input('Do you want to change teacher asigned to course(y/n):')
                        if(chktec.lower() in ['y', 'yes']):
                            eList[3] = input('Enter new teacher id:')
                            if not(self.chkTecID(eList[3])):
                                print("Invalid Teacher ID. This teacher does not exist.")
                                return

                        eStr = f'{eList[0]}, {eList[1]}, {eList[2]}, {eList[3]}'
                    Data.append(eStr)

                if(chkId):
                    with open('project/Core python/data/course.txt','w') as fp:
                        for eStr in Data:
                            fp.write(eStr)
                    print('Course updated successfully.')

                else:
                    print(f'{id} course not found.')

        def DelCourse(self):
            Data = []
            id = input('Enter course ID:')
            chkId = False
            with open('project/Core python/data/course.txt','r') as fp:
                    for eStr in fp:
                        eList = eStr.split(', ')
                        if(id == eList[0]):
                            chkId = True
                        else:
                            Data.append(eStr)

            if(chkId):
                with open('project/Core python/data/course.txt','w') as fp:
                    for eStr in Data:
                        fp.write(eStr)
                print('Course deleted successfully.')
            
            else:
                print(f'{id} course not found')

        
        def ShowAllCourse(self):
            table_data = []

            with open('project/Core python/data/course.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if len(parts) >= 4:
                        course_id = parts[0]
                        course_name = parts[1]
                        details = parts[2]
                        teacher_id = parts[3]
                        table_data.append([course_id, course_name, details, teacher_id])

            headers = [
                "{}Course ID{}".format(BOLD, RESET),
                "{}Course Name{}".format(BOLD, RESET),
                "{}Details{}".format(BOLD, RESET),
                "{}Teacher ID{}".format(BOLD, RESET),
            ]

            print(tabulate(table_data, headers=headers, tablefmt="grid"))


        def ViewAssignCourse(self):
            id = input('Enter your ID: ')

            if not(self.chkTecID(id)):
                print('Invalid teacher ID.')
                return

            table_data = []
            found = False

            with open('project/Core python/data/course.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if len(parts) == 4:
                        cid, cnm, details, teacherId = parts

                        if teacherId == id:
                            found = True
                            table_data.append([cid, cnm, details, teacherId])

            if not found:
                print("No courses assigned.")
                return

            headers = [
                "{}Course ID{}".format(BOLD, RESET),
                "{}Course Name{}".format(BOLD, RESET),
                "{}Details{}".format(BOLD, RESET),
                "{}Teacher ID{}".format(BOLD, RESET),
            ]

            print(tabulate(table_data, headers=headers, tablefmt="grid"))

        def EnrolledStu(self):
            cid = input("Enter Course ID: ").strip()

            table_data = []
            found = False

            # Scan student file
            with open('project/Core python/data/student.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')

                    if len(parts) >= 3:
                        student_id = parts[0]
                        student_name = parts[1]
                        course_ids = parts[2].split('|')

                        # Check if student has the course
                        if cid in course_ids:
                            table_data.append([student_id, student_name])
                            found = True

            if not found:
                print("No students enrolled in this course OR invalid course ID.")
                return

            headers = [
                "{}Student ID{}".format(BOLD, RESET),
                "{}Student Name{}".format(BOLD, RESET)
            ]

            print(tabulate(table_data, headers=headers, tablefmt="grid"))
            
        def UpdCourseDetais(self):
            Data = []
            id = input('Enter course ID:')
            chkId = False
            with open('project/Core python/data/course.txt','r') as fp:
                for eStr in fp:
                    eList = eStr.split(', ')
                    if(id == eList[0]):
                        chkId = True
                        eList[2] = input('Enter new course details:')
                        eStr = f'{eList[0]}, {eList[1]}, {eList[2]}, {eList[3]}'
                    Data.append(eStr)

            if(chkId):
                with open('project/Core python/data/course.txt','w') as fp:
                    for eStr in Data:
                        fp.write(eStr)
                print('Course updated successfully.')

            else:
                print(f'{id} course not found.')

        def chkStuID(self,sid):
            with open('project/Core python/data/student.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if parts[0] == sid:  
                        return True
            return False
        
        def Enroll(self):
            sid = input("Enter Student ID: ").strip()

            if not self.chkStuID(sid):
                print("Invalid Student ID.")
                return

            cid = input("Enter Course ID to enroll: ").strip()

            if not self.chkCourseID(cid):
                print("Invalid Course ID.")
                return

            data = []
            enrolled = False

            with open('project/Core python/data/student.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if parts[0] == sid:
                        # Get existing courses (split by |)
                        courses = parts[2].split('|')

                        # Check if already enrolled
                        if cid in courses:
                            print("Student already enrolled in this course.")
                            return

                        # Add new course
                        courses.append(cid)

                        # Rebuild line
                        updated_line = f"{parts[0]}, {parts[1]}, {'|'.join(courses)}\n"
                        data.append(updated_line)
                        enrolled = True
                    else:
                        data.append(line)

            # Write back
            with open('project/Core python/data/student.txt', 'w') as fp:
                fp.writelines(data)

            if enrolled:
                print("Student enrolled successfully!")





        def GetCourse(self):
            sid = input("Enter Student ID: ").strip()

            # Find student
            with open('project/Core python/data/student.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if parts[0] == sid:
                        student_name = parts[1]
                        course_ids = parts[2].split('|')
                        break
                else:
                    print("ID not found...")
                    return

            print(f"\nStudent Name: {student_name}\n")

            table_data = []

            # Collect course information
            for cid in course_ids:
                cid = cid.strip()
                with open('project/Core python/data/course.txt', 'r') as fp2:
                    for cLine in fp2:
                        cParts = cLine.strip().split(', ')
                        if len(cParts) < 4:
                            continue
                        if cParts[0] == cid:
                            table_data.append([cParts[0], cParts[1], cParts[2], cParts[3]])
                            break

            # Bold headers using Colorama
            headers = [
                "{}Course ID{}".format(BOLD, RESET), 
                "{}Course Name{}".format(BOLD, RESET), 
                "{}Details{}".format(BOLD, RESET), 
                "{}Teacher ID{}".format(BOLD, RESET), 
            ]

            print(tabulate(table_data, headers=headers, tablefmt="grid"))
        

        def GetCourseByID(self):
            cid = input("Enter Course ID: ").strip()

            found = False
            table_data = []

            with open('project/Core python/data/course.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if len(parts) >= 4 and parts[0] == cid:
                        course_id = parts[0]
                        course_name = parts[1]
                        details = parts[2]
                        teacher_id = parts[3]

                        table_data.append([course_id, course_name, details, teacher_id])
                        found = True
                        break

            if not found:
                print("Invalid Course ID.")
                return

            headers = [
                "{}Course ID{}".format(BOLD, RESET),
                "{}Course Name{}".format(BOLD, RESET),
                "{}Details{}".format(BOLD, RESET),
                "{}Teacher ID{}".format(BOLD, RESET),
            ]

            print(tabulate(table_data, headers=headers, tablefmt="grid"))


        def registerTeacher(self):
            print("\n--- Register New Teacher ---")

            tid = input("Enter Teacher ID (e.g., T101): ").strip()

            # Check  TeacherID 
            with open('project/Core python/data/teacher.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if parts[0] == tid:
                        print("Teacher ID already exists! Choose another ID.")
                        return

            name = input("Enter Teacher Name: ").strip()
            subject = input("Enter Subject: ").strip()
            salary = input("Enter Salary: ").strip()

            # Save teacher details
            with open('project/Core python/data/teacher.txt', 'a') as fp:
                fp.write(f"{tid}, {name}, {subject}, {salary}\n")

            # Create login credentials
            username = input("Create login username: ").strip()

            # Check if username already exists
            with open('project/Core python/users.txt', 'r') as fp:
                for line in fp:
                    if username == line.split(',')[0].strip():
                        print("Username already taken! Choose another username.")
                        return

            password = encryptPassword(masked_input("Create login password: "))

            # Save login details
            with open('project/Core python/users.txt', 'a') as fp:
                fp.write(f"{username}, teacher, {password}\n")

            print("\nTeacher registered & login created successfully.")



               

        def registerStudent(self):
            print("\n--- Register New Student ---")

            sid = input("Enter Student ID (e.g., S301): ").strip()

            # Check Student ID already
            with open('project/Core python/data/student.txt', 'r') as fp:
                for line in fp:
                    parts = line.strip().split(', ')
                    if parts[0] == sid:
                        print("Student ID already exists! Choose another ID.")
                        return

            name = input("Enter Student Name: ").strip()
            cid = input("Enter Course ID: ").strip()

            # Save student details
            with open('project/Core python/data/student.txt', 'a') as fp:
                fp.write(f"{sid}, {name}, {cid}\n")

            # Create login credentials
            username = input("Create login username: ").strip()

            # Check username 
            with open('project/Core python/users.txt', 'r') as fp:
                for line in fp:
                    if username == line.split(',')[0].strip():
                        print("Username already taken! Choose another username.")
                        return

            password = encryptPassword(masked_input("Create login password: "))

            # Save login details
            with open('project/Core python/users.txt', 'a') as fp:
                fp.write(f"{username}, student, {password}\n")

            print("\nStudent registered & login created successfully.")






    except FileNotFoundError as e:
        print('Fileerror:', e)
    except ValueError as e:
        print('ValueError:', e)
    except Exception as e:
        print('Error:', e)
    except Exception as e:
        print('Error:', e)


if(__name__ =='__main__'):
    # t1=ManagementSy()
    # t1.UpdTeacher()
    c1=ManagementSy()
    # s1.AddStudent()
    # s1.UpdStudent()
    # c1.AddCourse()
    # c1.ViewAssignCoourse()
    # c1.EnrolledStu()
    # c1.UpdCourseDetais()
    # c1.Enroll()
    # c1.GetCourse()
    c1.SearchCourse()
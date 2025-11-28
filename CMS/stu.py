class Stu:
    def __init__(self, id, name, cId):
        self.sid = id
        self.snm = name
        # self.sc = course
        self.cid = cId


    def __str__(self):
        return f'{self.sid}, {self.snm}, {self.cid}'

if(__name__ == '__main__'):
    s1 = Stu(101, 'sam', 501)
    print(s1)
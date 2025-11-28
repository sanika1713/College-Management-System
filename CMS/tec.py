class Tec:
    def __init__(self,id,name,sub,sal):
        self.tid = id
        self.tnm = name 
        self.tsub = sub
        self.sal = sal

    def __str__(self):
        return f'{self.tid}, {self.tnm}, {self.tsub}, {self.sal}'
    
if(__name__ == '__main__'):
    t1 = Tec(101, 'sam', 'Python', 45000)
    print(t1)
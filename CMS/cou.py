class Cou:
    def __init__(self, id, name, details, tecId):
        self.cid = id
        self.cnm =name
        self.cd = details
        self.tid = tecId

    def __str__(self):
        return f'{self.cid}, {self.cnm}, {self.cd}, {self.tid}'
    
if(__name__ == '__main__'):
    c1 = Cou(101, 'Python', 'This is a programming language')
    print(c1)
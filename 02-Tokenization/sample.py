class Person:
    def __init__(self, name, no):
        self.name = name
        self.no = no
        
    def __repr__(self):
        return f'Person(name={self.name}, no={self.no})'
    
    def __str__(self):
        return f'{self.name}, {self.no}'
    
    def __getitem__(self, index):
        if index == 0:
            return self.name
        if index == 1:
            return self.no
        raise IndexError('index out of range')
        
        
    


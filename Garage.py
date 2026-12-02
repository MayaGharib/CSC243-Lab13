class Garage :
    def __init__(self,name,cars):
        self.name=name
        self.__cars=cars
        self.__open=False
        self.__moves=0
    def get_cars(self):
        return self.__cars
    def get_moves(self):
     return self.__moves
    def is_open(self):
        return self.__open
    def open_door(self):
        if self.__open:
            print('Already open')
        else:
         self.__open=True
         print('Door open')
    def close_door(self):
        if not self.__open:
            print('Already closed')
        else:
            self.__open=False
            print('Door closed')
    def __str__(self):
        if self.__open:
           return 'Garage '+self.name+': '+str(self.__cars)+' cars, open'
        else:
            return 'Garage '+self.name+': '+str(self.__cars)+' cars, closed'
    def __door_ok(self):
     return self.__open 
    def __space_ok(self,n):
        if self.__cars+n<=6:
            return True
        else:
            return False
    def __cars_ok(self,n):
        if n<=self.__cars:
            return True
        else:
            return False
    def __ready_in(self,n):
        if self.__open and self.__space_ok(n):
            return True
        else:
            return False
    def can_enter(self,n):
        return self.__ready_in(n)
    def enter(self,n):
        if n<=0:
            print('Invalid number')
        elif not self.__open:
            print('Door closed')
        elif not self.__space_ok(n):
            print('Garage full')
        else:
            self.__cars+=n
            self.__moves+=1
            print(f'In: {n} car(s).')
    def leave(self,n):
        if n<=0:
            print('Invalid number')
        elif not self.__open:
            print('Door closed')
        elif not self.__cars_ok(n):
            print('Not enough cars')
        else:
            self.__cars-=n
            self.__moves+=1
            print(f'Out: {n} car(s).')

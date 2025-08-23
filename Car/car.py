# # name='Nyein'
# # # print(type(name)) # class is blue print
# # print(name.upper())

# class Car :           #give name must be C letter.
#     def __init__(self):  #function(method) init / object for Car
#         self.name='lamborghini'
#         self.wheels=4  #attribute

#     def drive(self):
#         print(f'{self.name} is driving')
        
# lambo=Car()
# # print(lambo.wheels)
# # print(lambo.name)
# lambo.drive()

class Car : 
    sterrigWheel=1 # class level attribute # same method save
    def __init__(self,name,wheels):
        self.name=name # instant level attribute # different method
        self.wheel=wheels #self or instant

    def drive(self):
        print(f'{self.name}is driving')
    
    @classmethod
    def common(cls):
        print(f'all car has only{cls.sterrigWheel} sterring wheel')
lambo=Car('Lamborghini',4)
#lambo.drive()
#print(lambo.sterrigWheel)
print(lambo.common())
# marcedes=Car('Marcedes',4)
# marcedes.drive();

#print(Car.common())
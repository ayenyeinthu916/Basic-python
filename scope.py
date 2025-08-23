#global variable
name='Nyein'
def sayMyname():
    #local variable# if else def 
    name='Auora'
    print(name);#Auora

sayMyname();
print(name);#Nyein


name='Nyein'
def sayMyname():
    global name;
    name='Auora'
    print(name);#Nyein

sayMyname();
print(name);#Nyein

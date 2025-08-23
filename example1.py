person={}

while True:
    name=input('name:')
    age=input('age:')
    person[ name]=age

    another=input('another y/n:')
    if another == 'y': 
        continue
    else:
        break

# for (key,value)in person.items():
#     print(f'{key} is {value} years old')

# ages=list(person.values()) #['50', '54', '20']
# print(ages)
# for age in set(ages): # set is not for sort
#     print(age);

ages=list(person.values()) #['50', '54', '20']
for age in set(ages): # set is not for sort
    count=ages.count(age)
    print(f'{age} years old - {count}'); 


#20 years old -1
#40 years old -1
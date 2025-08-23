#module is python file
#module is using large python file
#package is saveing many module (one or many module)
#package built, need folder

# from Car import Car
# lambo=Car('Lamborghini',4)
# lambo.common()

from Car.car import Car
from Car.functions import checkEngine

lambo=Car('lamborghini',4);
print(lambo.name);

checkEngine();

# from abc import ABC,abstractclassmethod
# class Product:
#     def __init__(self, name, price):
#         self.name=name
#         self.price=price
#     @abstractclassmethod
#     def dicount_price(self):
#         pass
# class Promo(Product):
#     def dicount_price(self):
#         return self.price *0.8
# class PromoX2(Product):
#     def dicount_price(self):
#         return self.price *0.4
    
# phone=[Promo('Айфон 15 ',100000),PromoX2('Айфон 17 ',150000)]
# for ph in phone:
#     print(ph.dicount_price())
     
# class Duck:
#     def __init__(self,name):
#         self.name=name
#     def make_sound(self):
#         return "кря-кря-кря"
#     def swim(self):
#         return "Утка плавает"
    
# class Dog:
#     def __init__(self, name):
#         self.name = name
#     def make_sound(self):
#         return "Гав-гав"
#     def run(self):
#         return "Собака бегает"
    
# class Fish:
#     def __init__(self, name):
#         self.name = name
#     def swim(self):
#         return "Рыба плавает"

# class Robot:
#     def __init__(self,name):
#         self.name=name
#     def walk(self):
#         return "Робот гуляет"
#     def make_sound(self):
#         return "Бип-бип"
    
# def swim_anmail(animal):
#     if hasattr(animal, "swim"):
#         return animal.swim()
#     else:
#         return f"Животное не плавает"
    
# def make_sound_animal(animal):
#     if hasattr(animal,"make_sound"):
#         return animal.make_sound()
#     else:
#         print("Животное не издает звуков")

# animals=[Duck("Дональд дак"),Dog("Николай"),Fish("Леня"),Robot("Марина")]
# for animal in animals:
#     print(make_sound_animal(animal))

# for an in animals:
#     print(swim_anmail(animal))

# from abc import ABC, abstractmethod
# class Pay(ABC):
#     def __init__(self, summa, sp_pay):
#         self.summa = summa
#         self.sp_pay = sp_pay
#     @abstractmethod
#     def price_pay(self):
#         pass

# class Nal_pas(Pay):
#     def price_pay(self):
#         return self.summa - (self.summa * 0.01)

# class Pr_pas(Pay):
#     def price_pay(self):
#         return self.summa - (self.summa * 0.03)
    
# sp=[Nal_pas(4000,"Наличные"),Pr_pas(4000,"Перевод")]

# for i in sp:
#     print(i.price_pay())

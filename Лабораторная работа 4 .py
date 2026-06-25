# Задача 1: Базовый класс Pet с геттерами и сеттерами
class Pet:
    def __init__(self, name, breed, age):
        # Напиши решение тут
        self._name = name
        self._breed = breed
        self._age = age
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value
    
    @property
    def breed(self):
        return self._breed
    
    @breed.setter
    def breed(self, value):
        self._breed = value
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        self._age = value


# Пример использования:
pet = Pet("Лара", "Кошка", 3)
print(pet.name)  # Лара
pet.age = 4
print(pet.age)  # 4


# Задача 2: Классы-наследники Cat и Dog
class Cat(Pet):
    def __init__(self, name, breed, age, favorite_toy):
        # Напиши решение тут
        super().__init__(name, breed, age)
        self._favorite_toy = favorite_toy
    
    @property
    def favorite_toy(self):
        return self._favorite_toy
    
    @favorite_toy.setter
    def favorite_toy(self, value):
        self._favorite_toy = value
    
    def play(self):
        return f"{self._name} играет с {self._favorite_toy}"


class Dog(Pet):
    def __init__(self, name, breed, age, trick):
        # Напиши решение тут
        super().__init__(name, breed, age)
        self._trick = trick
    
    @property
    def trick(self):
        return self._trick
    
    @trick.setter
    def trick(self, value):
        self._trick = value
    
    def perform_trick(self):
        return f"{self._name} выполняет трюк: {self._trick}"


# Пример использования:
cat = Cat("Лара", "Кошка", 3, "мячик")
dog = Dog("Рекс", "Собака", 5, "крутит хвост")

print(cat.name)  # Лара
cat.favorite_toy = "ниточка"
print(cat.play())  # Лара играет с ниточка
print(dog.name)  # Рекс
print(dog.perform_trick())  # Рекс выполняет трюк: крутит хвост


# Задача 3: Полиморфизм с методом sound()
class PetWithSound:
    def __init__(self, name, breed, age):
        self._name = name
        self._breed = breed
        self._age = age

    def sound_method(self):
        raise NotImplementedError("Метод sound должен быть переопределен в дочернем классе")


class CatWithSound(PetWithSound):
    def __init__(self, name, breed, age, favorite_toy=None):
        # Напиши решение тут
        super().__init__(name, breed, age)
        self._favorite_toy = favorite_toy
    
    def sound_method(self):
        return "Meow!"
    
    @property
    def sound(self):
        return f"{self._name} says: {self.sound_method()}"


class DogWithSound(PetWithSound):
    def __init__(self, name, breed, age, trick=None):
        # Напиши решение тут
        super().__init__(name, breed, age)
        self._trick = trick
    
    def sound_method(self):
        return "Woof!"
    
    @property
    def sound(self):
        return f"{self._name} says: {self.sound_method()}"


# Пример использования:
cat = CatWithSound("Lara", "Cat", 3)
dog = DogWithSound("Rex", "Dog", 5)

print(cat.sound)  # Lara says: Meow!
print(dog.sound)  # Rex says: Woof!
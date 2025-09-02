# Задание: Создать класс User с атрибутами username (строка), email (строка) и age (целое число).
# Реализовать метод __init__ для инициализации этих атрибутов и метод __str__ для представления объекта в виде строки.
class User:
    '''Класс пользователя с атрибутами username, email, и age.'''    
    def __init__(self, username: str, email: str, age: int):
        self.username = username
        self.email = email
        self.age = age
#
    def __str__(self):
        return f"us_str_Пользователь: (username={self.username}, email={self.email}, age={self.age})"
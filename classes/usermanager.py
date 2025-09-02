'''Менеджер пользователей, который позволяет добавлять, удалять и находить пользователей.'''
from classes.myer import UserAlreadyExistsError, UserNotFoundError
from classes.user import User
# Задание: Создать класс UserManager, который будет управлять пользователями.
# атрибутом класса должен быть словарь, где ключ - username, значение - объект User.
# Реализовать методы add_user, remove_user, find_user и list_users.
class UserManager:
    '''Менеджер пользователей, который позволяет добавлять, удалять и находить пользователей.'''
    users = {}  # словарь для хранения пользователей, ключ - username, значение - объект User
    def __init__(self):
        pass
#        self.users = {}   
#        print("usman_init_инициализация менеджера пользователей")
        #
    def add_user(self, user:User):
        '''Добавляет пользователя'''
#        print("usman_ad_us_добавление пользователя", user)
        if user.username in self.users:
            raise UserAlreadyExistsError(user.username)
        else:
            #добавляем пользователя в словарь
            self.users[user.username] = user
            print("usman_ad_us_пользователь добавлен",user)
#           print("usman_ad_us_текущий список пользователей",self.users)

    def remove_user(self, username:str):
        '''Удаляет пользователя с заданным именем.'''
        print("usman_rm_us_удаление пользователя", username)
        if username not in self.users:
           raise UserNotFoundError(username)
        else:
            # удаляем пользователя из словаря
            del self.users[username]
            print(f"usman_rm_us_Пользователь '{username}' удален.")
#
    def find_user(self, username:str):
        '''Находит и возвращает информацию о пользователе по имени.'''
        print("usman_fi_us_поиск пользователя", username)
        if username not in self.users:
            raise UserNotFoundError(username)
        else:
            return self.users.get(username, None)
        #
    @staticmethod
    def list_users():
        '''Возвращает список всех пользователей.'''
        return f'Список имен пользователей:  {list(UserManager.users.keys())}'
    #
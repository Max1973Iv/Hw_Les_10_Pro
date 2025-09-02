'''пользовательские исключения'''
class UserAlreadyExistsError(Exception):
    '''ошибка: пользователь с таким именем уже существует'''
    def __init__(self, username):
        self.username = username
        super().__init__()
    def __str__(self):
        return f"my_aex_Пользователь '{self.username}' уже существует."
#
class UserNotFoundError(Exception):
    '''ошибка: пользователь с таким именем не найден'''
    def __init__(self, username):
        self.username = username
        super().__init__()
    def __str__(self):
        return f"my_nf_Пользователь '{self.username}' не найден."
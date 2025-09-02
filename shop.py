# пример добавления пользователя
from classes.user import User
from classes.usermanager import UserManager
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
#
# пример добавления пользователя
print('пример добавления 1 пользователя')
try:
    UserManager().add_user(User("Вася","jhf@kj.uy",34))
except Exception as e:
    print("Ошибка: ", e)
print(UserManager().list_users())
#
# следующий пользователь:
print('пример добавления 2 пользователя')
try:
    UserManager().add_user(User("Петя","hgf@fg,ru",23))
except Exception as e:
    print("Ошибка: ", e)
print(UserManager().list_users())
#
# попытка добавить пользователя с существующим именем
print('пример добавления 3 пользователя с существующим именем')
try:
    UserManager().add_user(User("Вася","jhf@kj.uy",34))
except Exception as e:
    print("Ошибка: ", e)
    print(UserManager().list_users())
#
# попытка удалить не существующего пользователя
print('пример удаления не существующего пользователя')
try:
    UserManager().remove_user("Васо")
except Exception as e:
    print("Ошибка: ", e)
print(UserManager().list_users())
#
# попытка найти несуществующего пользователя
print('пример поиска несуществующего пользователя')
try:
    print(UserManager().find_user("Жужа"))
except Exception as e:
    print("Ошибка: ", e)
print(UserManager().list_users())
#
# попытка найти существующего пользователя
print('пример поиска существующего пользователя')
try:
    print(UserManager().find_user("Петя"))
except Exception as e:
    print("Ошибка: ", e)
    print(UserManager().find_user("Жужа"))
print(UserManager().list_users())
#


# Импорт настроек из модуля configuration, который содержит параметры конфигурации, такие как URL сервиса
import configuration

# Импорт библиотеки requests для выполнения HTTP-запросов
import requests

#def post_new_user(user_body):
#    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH)

def post_new_user(body):
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_USER_PATH, json=body
    )    
#response = post_new_user(user_body)

# Импорт данных запроса из модуля data, в котором определены заголовки и тело запроса
import data
UI автотест для https://newprofilepic.com/?aid=123

Описание:
- Открывает страницу
- Передаёт фото через JS-функцию pw_onPhotosSelected
- Ожидает завершения генерации
- Нажимает кнопку Save & Share
- Извлекает ссылку на результат
- Проверяет доступность файла (HTTP 200)

Запуск:
pytest main.py -v -s

Зависимости:
selenium
pytest
requests

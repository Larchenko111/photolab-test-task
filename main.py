import time
import re
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def test_newprofilepic():

    options = Options()
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://newprofilepic.com/?aid=123")
        time.sleep(5)

        driver.execute_script("""
            pw_onPhotosSelected({
                photos: [{
                    image_url: "https://photolab-tester2.photo-cdn.net/storage/cd/e7/c4/181.jpeg"
                }]
            });
        """)
        print("Фото отправлено")

        time.sleep(25)

        buttons = driver.find_elements("tag name", "button")
        for btn in buttons:
            if "СОХРАНИТЬ" in btn.text.upper() or "SAVE" in btn.text.upper():
                btn.click()
                break

        print("Нажали кнопку сохранения")
        time.sleep(5)

        page_source = driver.page_source

        match = re.search(
            r'https?://(worker-images|temp-images)-\d+\.ws\.pho\.to/\S+\.(jpg|jpeg)',
            page_source
        )

        assert match, "Ссылка на результат не найдена"

        download_url = match.group(0)
        print("Найден URL:", download_url)

        response = requests.head(download_url, allow_redirects=True, timeout=10)
        assert response.status_code == 200

        print("Файл доступен, статус 200")
        print("ТЕСТ ПРОЙДЕН УСПЕШНО")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_newprofilepic()
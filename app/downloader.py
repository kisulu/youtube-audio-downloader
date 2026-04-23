import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Y2MateDownloader:
    def __init__(self, download_folder):
        self.download_folder = download_folder
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)

    def download_audio(self, youtube_url):
            self.driver.get("https://v15.www-y2mate.com/")
            wait = WebDriverWait(self.driver, 60)

            # Input
            input_box = wait.until(
                EC.presence_of_element_located((By.NAME, "q"))
            )
            input_box.clear()
            input_box.send_keys(youtube_url)

            # Start
            start_btn = wait.until(
                EC.element_to_be_clickable((By.ID, "submit"))
            )
            start_btn.click()

            # Wait for tabs
            # wait.until(EC.presence_of_element_located((By.ID, "selectTab")))

            # Click Audio tab
            # audio_tab = wait.until(
            #     EC.element_to_be_clickable((
            #         By.XPATH, "//a[@data-tab='mp3']"
            #     ))
            # )
            # audio_tab.click()

            # Wait for download button
            download_btn = WebDriverWait(self.driver, 60).until(
                EC.presence_of_element_located((
                    By.XPATH, "//button[@data-format='mp3' and @data-note='320']"
                ))
            )

            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", download_btn)
            time.sleep(1)

            # Click using JS
            self.driver.execute_script("arguments[0].click();", download_btn)

            print("Clicked 320kbps download button")

            # Wait for actual download link
            real_download = wait.until(
                EC.presence_of_element_located((
                    By.XPATH, "//a[contains(@href,'download')]"
                ))
            )

            download_link = real_download.get_attribute("href")

            self._save_file(download_link)

    #     except Exception as e:
    #         print(f"Error downloading {youtube_url}: {e}")

    # def _save_file(self, url):
    #     response = requests.get(url, stream=True)

    #     filename = url.split("/")[-1].split("?")[0]
    #     path = f"{self.download_folder}/{filename}.mp3"

    #     with open(path, "wb") as file:
    #         for chunk in response.iter_content(1024):
    #             file.write(chunk)

    #     print(f"Downloaded: {path}")

    # def close(self):
    #     self.driver.quit()
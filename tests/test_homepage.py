from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_page_title(driver, base_url):
    driver.get(base_url)
    assert "Task Manager" in driver.title


def test_heading_shows_student_name(driver, base_url):
    driver.get(base_url)
    heading = driver.find_element(By.ID, "heading").text
    assert "Faran Burki" in heading
    assert "FA23-BCS-057" in heading


def test_backend_and_database_connected(driver, base_url):
    driver.get(base_url)
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.ID, "status"), "Database: connected")
    )

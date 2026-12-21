import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def task_titles(driver):
    # Read all titles in one step in the browser, so a list rebuild
    # between find and .text cannot cause a stale element error.
    return driver.execute_script(
        "return Array.from(document.querySelectorAll('#task-list .task-title'))"
        ".map(e => e.textContent);"
    )


def add_task(driver, title):
    box = driver.find_element(By.ID, "task-input")
    box.clear()
    box.send_keys(title)
    driver.find_element(By.ID, "add-btn").click()
    WebDriverWait(driver, 10).until(lambda d: title in task_titles(d))


def test_add_task(driver, base_url):
    driver.get(base_url)
    title = f"Selenium task {int(time.time())}"
    add_task(driver, title)
    assert title in task_titles(driver)


def test_delete_task(driver, base_url):
    driver.get(base_url)
    title = f"Delete me {int(time.time())}"
    add_task(driver, title)
    xpath = f"//li[span[@class='task-title' and text()='{title}']]//button[@class='delete-btn']"
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, xpath))).click()
    WebDriverWait(driver, 10).until(lambda d: title not in task_titles(d))
    assert title not in task_titles(driver)

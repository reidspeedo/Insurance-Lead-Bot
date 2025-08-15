from selenium.webdriver.common.by import By
import keyring
import os
import logging
import random
import time

def web_login(driver):
    actions = {
        "login": "okta-signin-submit",
        "sec_answer": "input68",
        "eCMS": "//img[@src='images/adeReDesign/eCMS-BoB-new.png']",
        "eCMS-main": "new window",
        "eCMS-leads": "new window"
    }

    for action, val in actions.items():
        time.sleep(random.randint(0,5))
        logging.info(action)
        if action == 'login':
            # Update these environment variables for your use case
            username = os.environ.get("WEB_USERNAME")
            driver.find_element(By.ID, "okta-signin-username").send_keys(username)
            time.sleep(random.randint(0,3))
            driver.find_element(By.ID, "okta-signin-password").send_keys(keyring.get_password("webapp", username))
            time.sleep(random.randint(0,3))
            driver.find_element(By.ID,"okta-signin-submit").click()
        elif action == 'sec_answer':
            # Update this security answer for your use case
            driver.find_element(By.ID, "input68").send_keys("YourSecurityAnswer")
            time.sleep(random.randint(0,3))
            driver.find_element(By.XPATH, "//input[@value='Verify']").click()
        elif action == 'pop_up':
            time.sleep(random.randint(0,3))
            try:
                driver.find_element(By.XPATH, "//a[@class='close button' and @href='#']").click()
            except:
                logging.warning(f'No {action} appeared')
        elif action == 'eCMS':
            time.sleep(random.randint(0,3))
            # Update this XPath to match your target website's structure
            driver.find_element(By.XPATH, "//img[@src='images/adeReDesign/eCMS-BoB-new.png']").click()
        elif action == 'eCMS-main':
            time.sleep(random.randint(0,3))
            driver.switch_to.window(driver.window_handles[2])
            # Update this XPath to match your target website's structure
            driver.find_element(By.XPATH, "//div[@class='trgreymain' and contains(text(), 'LEADS')]").click()
            time.sleep(random.randint(0,3))
            driver.find_element(By.XPATH, "//td[@class='dataEntryBoxinnertoday']").click()
        elif action == 'eCMS-leads':
            time.sleep(random.randint(0,3))
            eCMS_leads = driver.window_handles[1]
            driver.switch_to.window(eCMS_leads)
            return eCMS_leads

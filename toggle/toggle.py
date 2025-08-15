from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
from selenium.common.exceptions import StaleElementReferenceException
import datetime
import random
import time
import logging
import logging.config

logging.config.fileConfig(fname='file.conf', disable_existing_loggers=False)
logger = logging.getLogger('logger')
quit = False


def close_reopen(driver):
    driver.close()
    driver.switch_to.window(driver.window_handles[-1])
    # Update this XPath to match your target website's structure
    driver.find_element(By.XPATH, "//*[@id='availableCampaignTable']/tbody/tr[3]/td/table/tbody/tr[2]/td[1]/a").click()
    driver.switch_to.window(driver.window_handles[-1])

def web_toggle(driver, window=15, wait=[.37,.5], brk=True, testmode=True, phonenumber='+11111111111',knocked_out = False, remaining_leads=5):

    end_time = datetime.datetime.now() + datetime.timedelta(minutes = window) + datetime.timedelta(seconds=random.randint(0,60))
    kill = False

    lead_ids = []
    while datetime.datetime.now() <= end_time and kill != True:
        start_time = datetime.datetime.now()
        logger.info('Refresh Moment: {dt} / Running Until: {end_time}'.format(dt=start_time, end_time=end_time))
        driver.refresh()
        try:
            # Update these XPaths to match your target website's structure
            product_type = driver.find_elements(By.XPATH, "//table[@class='cLeadsTable']/tbody/tr/td[4]/label")
            if len(product_type) != 0:
                quote_premium = driver.find_elements(By.XPATH, "//table[@class='cLeadsTable']/tbody/tr/td[8]")
                quote_status = driver.find_elements(By.XPATH, "//table[@class='cLeadsTable']/tbody/tr/td[9]")
                age = driver.find_elements(By.XPATH, "//table[@class='cLeadsTable']/tbody/tr/td[7]")
                name = driver.find_elements(By.XPATH, "//table[@class='cLeadsTable']/tbody/tr/td[6]")

                for i, val in enumerate(product_type):
                    lead_id = f'{val.text}-{quote_premium[i].text}-{quote_status[i].text}-{age[i].text}-{name[i].text}'
                    if lead_id not in lead_ids:
                        if val.text == 'Home':
                            if 'n' in quote_premium[i].text:
                                quote_premium_logic = False
                            else:
                                quote_premium_logic = float(quote_premium[i].text.replace('$', '').replace(' ', '').replace(',', '')) >= 600

                            quote_status_logic = (quote_status[i].text == 'Knocked Out')
                            try:
                                age_logic = 27 < int(age[i].text) < 71
                            except Exception as e:
                                logger.info(e)
                                age_logic = False

                            if knocked_out:
                                logic = quote_premium_logic or (quote_status_logic and age_logic)
                            elif not knocked_out:
                                logic = quote_premium_logic

                            if logic:
                                string = "//table[@class='cLeadsTable']/tbody/tr[{num}]/td[1]/input".format(num=i + 1)
                                driver.find_element(By.XPATH, string).click()

                                if not testmode:
                                    driver.implicitly_wait(random.uniform(wait[0], wait[1]))
                                    driver.find_element(By.ID, "impBtnTop").click()
                                    driver.implicitly_wait(random.uniform(wait[0], wait[1]))
                                    Alert(driver).accept()

                                lead_ids.append(lead_id)
                                time.sleep(1)
                                close_reopen(driver)
                                time.sleep(1)

                                if brk:
                                    kill = True
                                    break

                            elif not logic:
                                logger.info(f'Lead did not qualify for download: \n Type: {val.text} \n Amount: {quote_premium[i].text} \n Status: {quote_status[i].text}/  \n Age: {age[i].text}')
                    elif lead_id in lead_ids:
                        logger.info(f'Already downloaded lead: {lead_id}')

        except StaleElementReferenceException:
            time.sleep(3)
            logger.error('Error occured: StaleElementReference Exception')

        except Exception as e:
            logger.error('Error occured: ', exc_info=True)
            kill = True

        if len(lead_ids) == remaining_leads:
            break

        finish_time = datetime.datetime.now()
        logger.info(f'Total processing time: {(finish_time - start_time).total_seconds()}')

    if quit:
        driver.quit()
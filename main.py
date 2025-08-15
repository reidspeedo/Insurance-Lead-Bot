from selenium import webdriver
import logging
import logging.config
import pause
import datetime
import random
from toggle import toggle
import time
import os

# Global config
log_file_path = "logfile.log"
path = "chromedriver"  # Update this path to your chromedriver location

# Configure Web Scraper
window = 9
wait = [.0001, .00002]
brk = False
testmode = False
phonenumber = '+1234567890'  # Generic phone number
knocked_out = True  # false will not grab them
all_leads = 5

# Schedule for the day
time_schedule = [ \
   "00:59", "01:29", "01:59", "02:29", "02:59", "03:59", "04:29", \
    "04:59", "05:29", "05:59","6:29", "06:59","7:16", "07:29", "07:59", "08:29",\
    "8:59","9:16","9:29","09:58","10:16","10:28","10:38","10:58",\
    "11:16","11:28","11:38", "11:58","12:16","12:28","12:38", \
    "12:58","13:16", "13:28","13:38", "13:58", "14:16","14:28",\
    "14:38","14:58","15:16", "15:28","15:38","15:59","16:16","16:28",\
    "16:38","16:59","17:16", "17:28","17:38", "17:59","18:17", "18:28", "18:38",\
    "18:59", "19:16", "19:28","19:39","20:18","20:29", "20:59", "21:18","21:29",\
    "22:00", "22:29", "22:59"]

# Configure Logging
try:
    os.remove(log_file_path)
except:
    print('No log file to delete')
logging.config.fileConfig(fname='file.conf', disable_existing_loggers=False)
logger = logging.getLogger('logger')


def start_chrome():
    # Initialize Selenium
    options = webdriver.ChromeOptions()
    options.add_argument('--incognito')
    options.add_argument('--ignore-certificate-errors')
    options.add_argument("--log-level=3")
    options.add_argument('--ignore-ssl-errors')
    chrome_driver_path = path
    driver = webdriver.Chrome(chrome_driver_path, options=options)
    driver.get("https://example.com/")  # Generic URL - update for your use case
    return driver

def start_schedule(driver, time_schedule, all_leads=5):
    count = 0
    logger.info(f'Total leads for schedule found so far: {count} / Leads remaining: {all_leads - count}')
    for i in time_schedule:
        current_date = datetime.datetime.today().strftime('%Y-%m-%d')
        next_runtime_as_string = f'{current_date} {i}:{random.randrange(1, 59)}'
        next_runtime = datetime.datetime.strptime(next_runtime_as_string, '%Y-%m-%d %H:%M:%S')
        wait_time = (next_runtime - datetime.datetime.now()).total_seconds()
        if wait_time > 0:
            logger.info(f'Toggle will start at next runtime: {next_runtime_as_string} ')
            sleep_calc(next_runtime)
            pause.until(next_runtime)
            try:
                add_count = toggle.web_toggle(driver, window=window, wait=wait, brk=brk, testmode=testmode,
                                      phonenumber=phonenumber, knocked_out=knocked_out, remaining_leads=all_leads-count)
                count += add_count
            except Exception as e:
                logger.error('Error occured: ', exc_info=True)

            logger.info(f'Total leads for schedule found so far: {count} / Leads remaining: {all_leads-count}')
            if count == all_leads:
                logger.info(f'{count}/{all_leads} leads found. Stopping scheduled runs.')
                logger.info(count)
                break

        else:
            logger.warning(f'Next runtime is: {i} but this is before the current moment')



def sleep_calc(next_runtime):
    seconds_until_next_run = (next_runtime - datetime.datetime.now()).total_seconds()
    sleep1 = (seconds_until_next_run / 3) + random.randint(-20, 20)
    sleep2 = (seconds_until_next_run / 3) + random.randint(-20, 20)
    if seconds_until_next_run >= 600:  # 10 minutes
        logger.info(f'Time interval before next run is > 10 minutes. Program will refresh window in {round(sleep1 / 60, 2)} minutes then refresh again in another {round((sleep2) / 60, 2)} minutes to avoid timeout.')
        time.sleep(sleep1)
        driver.refresh()
        logger.info(f'1st Refresh to avoid timeout. Refresh Moment: {datetime.datetime.now()}')
        time.sleep(sleep2)
        driver.refresh()
        logger.info(f'2nd Refresh to avoid timeout. Refresh Moment: {datetime.datetime.now()}')
    else:
        logger.info('Next runtime < 10 minutes from now. No need to refresh to avoid timeout.')



if __name__ == "__main__":
    commands = "\n Valid inputs: \n 'start chrome' \n 'login' \n 'start toggle' \n 'start schedule' \n 'commands' \n 'exit'"
    print(commands)
    while True:
        user_input = input("\n User Input:")
        if user_input == 'start chrome':
            driver = start_chrome()
        elif user_input == 'start toggle':
            driver.switch_to.window(driver.window_handles[1])
            toggle.web_toggle(driver, window=window, wait=wait, brk=brk, testmode=testmode, phonenumber=phonenumber, knocked_out=knocked_out, remaining_leads=all_leads)
        elif user_input == 'start schedule':
            driver.switch_to.window(driver.window_handles[1])
            start_schedule(driver, time_schedule, all_leads=all_leads)
        elif user_input == 'exit':
            break
        elif user_input == 'commands':
            print(commands)
        elif user_input == 'login':
            logger.warning('\n\n Functionality commented out. Uncomment line 125 in main')
            #login.web_login(driver)
        else:
            logger.warning("\n\n Please provide a valid command" + commands)

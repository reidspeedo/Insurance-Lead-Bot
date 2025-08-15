# Example Configuration File
# Copy this file to config.py and update with your settings

# Web Scraper Configuration
WINDOW_DURATION = 9  # Duration for each automation session in minutes
WAIT_INTERVALS = [0.0001, 0.00002]  # Random wait intervals between actions
BREAK_AFTER_FIRST = False  # Whether to stop after finding first lead
TEST_MODE = False  # Set to True for testing without actual actions
PHONE_NUMBER = '+1234567890'  # Contact number for notifications
INCLUDE_KNOCKED_OUT = True  # Whether to include "knocked out" leads
MAX_LEADS = 5  # Maximum number of leads to collect

# Schedule Configuration
TIME_SCHEDULE = [
    "00:59", "01:29", "01:59", "02:29", "02:59", "03:59", "04:29",
    "04:59", "05:29", "05:59", "06:29", "06:59", "07:16", "07:29", "07:59", "08:29",
    "08:59", "09:16", "09:29", "09:58", "10:16", "10:28", "10:38", "10:58",
    "11:16", "11:28", "11:38", "11:58", "12:16", "12:28", "12:38",
    "12:58", "13:16", "13:28", "13:38", "13:58", "14:16", "14:28",
    "14:38", "14:58", "15:16", "15:28", "15:38", "15:59", "16:16", "16:28",
    "16:38", "16:59", "17:16", "17:28", "17:38", "17:59", "18:17", "18:28", "18:38",
    "18:59", "19:16", "19:28", "19:39", "20:18", "20:29", "20:59", "21:18", "21:29",
    "22:00", "22:29", "22:59"
]

# File Paths
CHROME_DRIVER_PATH = "chromedriver"  # Path to ChromeDriver executable
LOG_FILE_PATH = "logfile.log"  # Path to log file
CONFIG_FILE_PATH = "file.conf"  # Path to logging configuration

# Target Website Configuration
TARGET_URL = "https://example.com/"  # Update with your target website

# Business Logic Configuration
MIN_QUOTE_PREMIUM = 600  # Minimum quote premium amount
MIN_AGE = 27  # Minimum age for leads
MAX_AGE = 71  # Maximum age for leads
PRODUCT_TYPE_FILTER = "Home"  # Product type to filter for

# XPath Selectors (Update these for your target website)
XPATH_SELECTORS = {
    "product_type": "//table[@class='cLeadsTable']/tbody/tr/td[4]/label",
    "quote_premium": "//table[@class='cLeadsTable']/tbody/tr/td[8]",
    "quote_status": "//table[@class='cLeadsTable']/tbody/tr/td[9]",
    "age": "//table[@class='cLeadsTable']/tbody/tr/td[7]",
    "name": "//table[@class='cLeadsTable']/tbody/tr/td[6]",
    "checkbox": "//table[@class='cLeadsTable']/tbody/tr[{num}]/td[1]/input",
    "submit_button": "impBtnTop",
    "campaign_link": "//*[@id='availableCampaignTable']/tbody/tr[3]/td/table/tbody/tr[2]/td[1]/a"
}

# Authentication Configuration
LOGIN_SELECTORS = {
    "username_field": "okta-signin-username",
    "password_field": "okta-signin-password",
    "submit_button": "okta-signin-submit",
    "security_answer_field": "input68",
    "verify_button": "//input[@value='Verify']",
    "close_popup": "//a[@class='close button' and @href='#']",
    "ecms_link": "//img[@src='images/adeReDesign/eCMS-BoB-new.png']",
    "leads_section": "//div[@class='trgreymain' and contains(text(), 'LEADS')]",
    "today_leads": "//td[@class='dataEntryBoxinnertoday']"
}

# Environment Variables (Set these in your environment)
# export WEB_USERNAME="your_username"
# export WEB_PASSWORD="your_password"  # Optional, can use keyring instead

# Keyring Configuration
KEYRING_SERVICE = "webapp"  # Service name for keyring
SECURITY_ANSWER = "YourSecurityAnswer"  # Update with your security answer 
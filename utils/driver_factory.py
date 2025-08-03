from selenium import webdriver

def get_driver(browser_name="chrome"):
    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        return webdriver.Chrome(options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")
import os
from datetime import date
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from PIL import Image
import time

your_name = "Sandhya"
today = date.today().strftime("%Y-%m-%d")
folder_name = f"FullPageScreenshots_{your_name}_{today}"
os.makedirs(folder_name, exist_ok=True)

urls = [
    "https://arxiv.org/abs/2508.14020",
    "https://education.nationalgeographic.org/resource/mount-everest/",
    "https://en.wikipedia.org/wiki/Cherry"
]

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

for idx, url in enumerate(urls, start=1):
    driver.get(url)
    time.sleep(2)  # Wait for page to load

    # Full-page screenshot logic below

    total_height = driver.execute_script("return document.body.scrollHeight")
    viewport_height = driver.execute_script("return window.innerHeight")
    num_scrolls = total_height // viewport_height + 1
    images = []
    for i in range(num_scrolls):
        driver.execute_script(f"window.scrollTo(0, {i * viewport_height});")
        time.sleep(0.5)
        screenshot_path = os.path.join(folder_name, f"Tab{idx}_part{i+1}.png")
        driver.save_screenshot(screenshot_path)
        images.append(screenshot_path)

    # Combine images

    image_objs = [Image.open(img) for img in images]
    total_stitch_height = sum(im.size[1] for im in image_objs)
    width = image_objs[0].size[0]
    stitched_image = Image.new('RGB', (width, total_stitch_height))
    y_offset = 0
    for im in image_objs:
        stitched_image.paste(im, (0, y_offset))
        y_offset += im.size[1]
    final_path = os.path.join(folder_name, f"Tab{idx}_{url.split('//')[1].split('/')[0]}.png")
    stitched_image.save(final_path)
    print(f"Saved full screenshot: {final_path}")

    # Remove partial images
    for img in images:
        os.remove(img)

driver.quit()
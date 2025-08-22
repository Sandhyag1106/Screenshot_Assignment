# Full Page Screenshot Automation

This project automates the process of capturing full-page screenshots of web pages opened in Google Chrome using Python and Selenium.

## Features
- Opens specified URLs in Chrome
- Scrolls through each page and captures multiple screenshots
- Stitches screenshots together to create a single full-page image
- Saves images in a folder named `FullPageScreenshots_Sandhya_<date>`

## Requirements
- Python 3.7+
- Google Chrome browser
- ChromeDriver (automatically managed by `webdriver-manager`)
- Python packages:
  - selenium
  - webdriver-manager
  - Pillow

## Installation
1. Create a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies:
   ```powershell
   pip install selenium webdriver-manager Pillow
   ```

## Usage
1. Edit the `urls` list in `fullpage_screenshot.py` to specify the web pages you want to capture.
2. Run the script:
   ```powershell
   .venv\Scripts\python.exe fullpage_screenshot.py
   ```
3. Screenshots will be saved in the folder `FullPageScreenshots_Sandhya_<date>`.

## Output
- Each tab will generate a single full-page screenshot named like `Tab1_arxiv_full.png`, `Tab2_education_full.png`, etc.

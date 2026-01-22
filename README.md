# 🛒 E-commerce Price Scraper

## 🚀 Overview
An automated Python tool designed to extract, clean, and structure product data from e-commerce platforms. Currently configured for *Books to Scrape*, this script harvests product titles and pricing, sanitizes the currency data, and exports actionable insights to a CSV format.

## 🛠️ Tech Stack
* **Python 3.10+**
* **BeautifulSoup4** (HTML Parsing)
* **Requests** (HTTP Networking)
* **CSV** (Data Serialization)

## 💡 Key Features
* **Automated Data Cleaning:** Converts raw strings (e.g., "£45.17") into floating-point numbers for analysis.
* **Error Handling:** Includes connectivity checks and robust extraction logic to prevent crashes on missing data.
* **Export Ready:** Instantly generates a `books.csv` file compatible with Excel/Tableau.

## ⚙️ How to Run
1.  Clone the repository:
    ```bash
    git clone [https://github.com/YOUR-USERNAME/ecommerce-scraper.git](https://github.com/YOUR-USERNAME/ecommerce-scraper.git)
    ```
2.  Install dependencies:
    ```bash
    pip install requests beautifulsoup4
    ```
3.  Run the extractor:
    ```bash
    python scraper.py
    ```
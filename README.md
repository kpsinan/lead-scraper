# Business Directory Scraper

A lightweight Python scraper designed to extract business leads (Company Name, Email, and Phone Number) from directory websites and export them directly to a CSV file.

## Features
* **Safe Extraction:** Gracefully handles missing elements and empty attributes.
* **Error Handling:** Built-in timeout and connection error logging.
* **CSV Export:** Automatically formats and saves scraped data using Pandas.

## Prerequisites

You'll need Python 3.7+ installed. Install the required dependencies using pip:

```bash
pip install -r requirements.txt
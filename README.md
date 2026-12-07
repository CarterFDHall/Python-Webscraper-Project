# Laptop and Price Webscraper

A Python-based automation tool that uses Selenium WebDriver to collect laptop pricing data from a live sample e-commerce website and provide interactive filtering, sorting, and export functionality.

This project was built to develop and demonstrate practical software automation concepts including browser automation, data extraction, input validation, data processing, error handling, and CSV generation for further data querying.

## Features

- Automated web scraping using Selenium and Microsoft Edge WebDriver
- Dynamic extraction of product names and pricing information
- Price-based filtering
- Keyword-based search functionality
- Alphabetical and price-based sorting
- CSV export for downstream analysis
- Input validation and error handling
- Multiple searches without re-scraping the dataset

## Technologies

- Python
- Selenium WebDriver
- Microsoft Edge WebDriver
- WebDriver Manager
- CSV File Handling

## Project Structure

```text
Laptop-Price-Finder/
├── laptop_finder.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

1. Launches an automated browser session using Selenium.
2. Collects laptop names and prices from the target website.
3. Stores the scraped data in memory for efficient querying.
4. Allows users to:
   - Filter products by maximum price
   - Search products by keyword
   - Sort results alphabetically
   - Sort results by price (ascending or descending)
5. Optionally exports results to a CSV file for further analysis.

## Skills Demonstrated

This project showcases several concepts commonly used in DevOps and automation-focused roles.

### Automation

- Browser automation using Selenium
- Automated data collection workflows
- Reusable script design
- Interactive command-line automation

### Software Engineering

- Modular function-based design
- Input validation
- Exception handling
- File I/O operations
- Code maintainability and organization

### Data Processing

- Data filtering
- Data sorting
- CSV export
- Simple ETL-style workflow (Extract, Transform, Load)

### Operational Reliability

- Graceful handling of invalid user input
- Error handling during web scraping
- Safe file export procedures
- Reusable in-memory data processing

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Laptop-Price-Finder.git
cd Laptop-Price-Finder
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Running the Program

```bash
python laptop_finder.py
```

## Example Workflow

1. Launch the application.
2. Enter a maximum budget.
3. Enter an optional laptop keyword such as:
   - ThinkPad
   - Aspire
   - Pavilion
   - Inspiron
   - Latitude
4. Select a sorting option:
   - Alphabetical
   - Lowest Price
   - Highest Price
5. Review the results and optionally export them to CSV.

## Future Improvements

Potential enhancements include:

- Scheduled scraping jobs
- Database integration with SQLite or PostgreSQL
- REST API implementation
- Docker containerization
- Logging and monitoring support
- CI/CD integration using GitHub Actions
- Cloud deployment

## Author

**Carter Hall**

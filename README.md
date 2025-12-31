# Price Intelligence System

A comprehensive price intelligence platform designed to scrape, process, analyze, and forecast product prices using web scraping, data transformation, and machine learning techniques.

## Overview

This project provides an end-to-end solution for price intelligence, enabling businesses to:

- Automatically collect product pricing data from web sources
- Clean and transform raw data for analysis
- Generate price forecasts using machine learning models
- Export insights to Excel dashboards for business intelligence

## Project Structure

```
price-intelligence/
├── scraper/
│   └── scraperselenium_scraper.py    # Web scraping module using Selenium
├── pipeline/
│   └── pipelineclean_transform.py    # Data cleaning and transformation
├── model/
│   └── modelprice_forecast.py        # Price forecasting using ML
├── dashboard/
│   └── dashboardexcel_export.py      # Excel dashboard generation
├── database/                          # Database storage (configured as needed)
├── raw_prices.csv                     # Raw scraped data
├── clean_prices.csv                   # Processed data
├── price_dashboard.xlsx               # Excel dashboard output
└── requirements.txt                   # Python dependencies
```

## Features

### 1. Web Scraping (`scraper/scraperselenium_scraper.py`)

- Automated web scraping using Selenium WebDriver
- Headless browser configuration for efficient data collection
- Extracts product titles and prices from target websites
- Exports raw data to CSV format

**Key Capabilities:**

- Headless browser operation
- Dynamic content handling
- Structured data extraction
- Automated data export

### 2. Data Pipeline (`pipeline/pipelineclean_transform.py`)

- Data cleaning and normalization
- Price format standardization
- Currency symbol removal and type conversion
- Data validation and quality assurance

**Processing Steps:**

- Removes currency symbols (e.g., £, $)
- Converts price strings to numeric values
- Validates data integrity
- Generates clean, analysis-ready datasets

### 3. Price Forecasting (`model/modelprice_forecast.py`)

- Machine learning-based price prediction
- Linear regression model for trend analysis
- Future price forecasting capabilities
- Statistical modeling for price trends

**Model Features:**

- Time-series price analysis
- Predictive modeling using scikit-learn
- Future price point predictions
- Trend identification

### 4. Dashboard Export (`dashboard/dashboardexcel_export.py`)

- Excel dashboard generation
- Business intelligence reporting
- Data visualization preparation
- Export-ready format for stakeholders

## Installation

### Prerequisites

- Python 3.7 or higher
- Chrome browser (for Selenium WebDriver)
- ChromeDriver (compatible with your Chrome version)

### Setup Instructions

1. **Clone or download the repository**

   ```bash
   cd price-intelligence
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Install ChromeDriver**
   - Download ChromeDriver from [ChromeDriver Downloads](https://chromedriver.chromium.org/downloads)
   - Ensure ChromeDriver is in your system PATH or project directory
   - Verify ChromeDriver version matches your Chrome browser version

## Usage

### Step 1: Scrape Price Data

Run the web scraper to collect raw price data:

```bash
python scraper/scraperselenium_scraper.py
```

This will generate `raw_prices.csv` containing the scraped product information.

### Step 2: Clean and Transform Data

Process the raw data to prepare it for analysis:

```bash
python pipeline/pipelineclean_transform.py
```

This will create `clean_prices.csv` with normalized price data.

### Step 3: Generate Price Forecasts

Run the machine learning model to predict future prices:

```bash
python model/modelprice_forecast.py
```

The model will output predicted future price values based on historical trends.

### Step 4: Create Excel Dashboard

Generate an Excel dashboard for business reporting:

```bash
python dashboard/dashboardexcel_export.py
```

This will create `price_dashboard.xlsx` with the processed data ready for visualization.

## Dependencies

The project requires the following Python packages:

- **scrapy** - Web scraping framework (optional, for advanced scraping)
- **selenium** - Browser automation for dynamic content
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **scikit-learn** - Machine learning algorithms
- **openpyxl** - Excel file generation and manipulation
- **mysql-connector-python** - Database connectivity (optional)

## Configuration

### Web Scraper Configuration

Modify `scraper/scraperselenium_scraper.py` to:

- Change target URLs
- Adjust scraping selectors
- Configure wait times
- Customize data extraction logic

### Model Configuration

Adjust `model/modelprice_forecast.py` to:

- Select different ML algorithms
- Modify forecast horizons
- Tune model parameters
- Add additional features

## Data Flow

```
Web Source → Scraper → raw_prices.csv → Pipeline → clean_prices.csv
                                                          ↓
                                    Model → Forecasts → Dashboard → price_dashboard.xlsx
```

## Output Files

- **raw_prices.csv**: Initial scraped data with original formatting
- **clean_prices.csv**: Processed data ready for analysis
- **price_dashboard.xlsx**: Excel dashboard with insights and visualizations

## Best Practices

1. **Data Collection**

   - Respect website robots.txt and terms of service
   - Implement rate limiting to avoid overloading servers
   - Use appropriate delays between requests

2. **Data Quality**

   - Validate scraped data before processing
   - Handle missing or malformed data gracefully
   - Implement error logging and monitoring

3. **Model Performance**

   - Regularly retrain models with new data
   - Validate forecast accuracy
   - Consider multiple model approaches

4. **Maintenance**
   - Monitor scraper for website changes
   - Update selectors as needed
   - Keep dependencies up to date

## Troubleshooting

### Common Issues

**ChromeDriver Not Found**

- Ensure ChromeDriver is installed and in PATH
- Verify ChromeDriver version matches Chrome browser
- Download from official ChromeDriver repository

**Scraping Failures**

- Check internet connectivity
- Verify target website is accessible
- Update CSS selectors if website structure changed
- Increase wait times for slow-loading content

**Data Processing Errors**

- Verify CSV file format and encoding
- Check for missing or null values
- Ensure price data is in expected format

## Future Enhancements

Potential improvements for the system:

- Database integration for persistent storage
- Real-time price monitoring and alerts
- Advanced ML models (ARIMA, LSTM, etc.)
- Multi-source price aggregation
- API endpoints for programmatic access
- Web dashboard interface
- Automated scheduling and reporting
- Price comparison across multiple vendors

## License

This project is provided as-is for educational and commercial use. Please ensure compliance with target website terms of service when scraping data.

## Contributing

Contributions are welcome! Please ensure:

- Code follows Python PEP 8 style guidelines
- New features include appropriate documentation
- Tests are added for new functionality
- Pull requests include clear descriptions

## Support

For issues, questions, or contributions, please refer to the project repository or contact the development team.

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Maintained by**: Price Intelligence Team

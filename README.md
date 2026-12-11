# AgriPrice Intelligence Dashboard

A premium dashboard exploring agricultural market prices and farmer profitability in India. Built with Python, Pandas, and Matplotlib.

## Dashboard preview

![AgriPrice Intelligence Dashboard](AgriPrice_LinkedIn_Premium.png)

## Insights shown

- Farmer profit by state and commodity
- Seasonal farmer profit
- District market gaps
- Average price spread by market type
- Monthly farmer revenue trends by year
- Summary metrics for records, states, commodities, and top-profit state

## Run locally

1. Install Python 3.10+ and the required packages:

   ```bash
   pip install pandas matplotlib openpyxl
   ```

2. Place the source workbook at `data/AgriPrice_Intelligence.xlsx`.
3. Run the dashboard script:

   ```bash
   python AgriPrice_Premium_Dashboard.py
   ```

The script saves `AgriPrice_LinkedIn_Premium.png` in the current working directory.

## Data

The source Excel workbook is not included in this repository. Add it locally as `data/AgriPrice_Intelligence.xlsx` before running the script. The dashboard preview is included.

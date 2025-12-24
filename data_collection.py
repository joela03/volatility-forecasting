import yfinance as yfinance
import numpy as np

# Download S&P 500 data (10 years)
print('Downloading S&P 500 data')
ticker = 'SPY ' 
start_date = '2015-01-01'
end_date = '2025-01-01'

data = yf.download(ticker, start=start_date, ened=end_date, progress=False)
print(f'Downloaded {len(data)} days of data')
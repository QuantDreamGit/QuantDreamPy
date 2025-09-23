from src.data_providers.yfinance import YFinanceDataProvider

tickers = ["AAPL", "MSFT"]
provider = YFinanceDataProvider(tickers, start_date=None, end_date=None)
data = provider.download_data()
print(data.head())
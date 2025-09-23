import yfinance as yf

class YFinanceDataProvider:
    def __init__(self, tickers, start_date=None, end_date=None):
        self.tickers = tickers
        self.data = None
        self.start_date = start_date
        self.end_date = end_date

    def download_data(self):
        self.data = yf.download(self.tickers, start=self.start_date, end=self.end_date)
        return self.data

    def get_data(self):
        return self.data
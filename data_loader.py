## data_loader.py 

import pandas as pd
import yfinance as yf
from pathlib import Path

# Определяем директорию для хранения исходных данных
# Мы используем просто "data", как было в вашем последнем выводе
DATA_RAW_DIR = Path("data") 
dtype_spec = {
            'Open': float, 
            'High': float, 
            'Low': float, 
            'Close': float, 
            'Adj Close': float, 
            'Volume': 'Int64' # Используем nullable Int64
        }
# Используем start_date и end_date для согласования с run.py
def load_data(tickers, start_date, end_date):
    master_data = {}
    DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)
    
    for ticker in tickers:
        file_path = DATA_RAW_DIR / f"{ticker}.csv"
        
        if file_path.exists():
            print(f"Чтение данных из файла для {ticker}...")
            # !!! Ваш оригинальный код !!!
            df = pd.read_csv(file_path, index_col=0, parse_dates=True,header=[0, 1],dtype=dtype_spec)
        else:
            print(f"Загрузка данных через yfinance для {ticker} и сохранение...")
            # !!! Ваш оригинальный код - используем start_date и end_date !!!
            df = yf.download(ticker, start=start_date, end=end_date, progress=False)
            print(f"печатаем содержимое df для {ticker} {df}")
            
            if not df.empty:
                df['Volume'] = df['Volume'].astype('Int64') 
                df.index.name = 'Date' 
                df.to_csv(file_path, index_label='Date') # Указываем имя колонки индекса при сохранении
            else:
                print(f"Внимание: Нет данных для {ticker}")
                continue

        if not df.empty:
            # Здесь неявная фильтрация не нужна, так как yfinance скачал ровно нужный диапазон
            master_data[ticker] = df
   
    return master_data

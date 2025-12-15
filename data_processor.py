# data_processor.py

import pandas as pd
import numpy as np

def create_master_dataset(data_frames_dict, tickers):
    # ... (код остается прежним, использует ffill/dropna) ...
    print("Создание мастер-датасета и обработка данных...")
    
    available_tickers = [t for t in tickers if t in data_frames_dict]
    if not available_tickers:
        print("Ошибка: Нет доступных данных для создания мастер-датасета.")
        return pd.DataFrame()

    first_ticker = available_tickers[0] # Исправлено: берем первый элемент списка
    master_df = pd.DataFrame(data_frames_dict[first_ticker]['Close']).copy()
    master_df.rename(columns={'Close': first_ticker}, inplace=True)
    
    for ticker in available_tickers[1:]:
        df_to_join = pd.DataFrame(data_frames_dict[ticker]['Close']).copy()
        df_to_join.rename(columns={'Close': ticker}, inplace=True)
        master_df = master_df.join(df_to_join, how='outer')
    
    master_df.ffill(inplace=True) 
    master_df.dropna(inplace=True)
    
    print(f"Мастер-датасет успешно создан. Размерность: {master_df.shape}")
    return master_df

def calculate_metrics(master_df):
    """
    Рассчитывает дневную логарифмическую доходность для всех активов в мастер-датасете.
    """
    print("Расчет дневной доходности...")
    returns_df = np.log(master_df / master_df.shift(1))
    returns_df.dropna(inplace=True)
    print(f"Расчет доходности завершен. Размерность DF доходностей: {returns_df.shape}")
    
    
    # --- 2. Кумулятивная (накопленная) доходность (Cumulative Returns) ---
    print("Расчет кумулятивной доходности...")
    # Расчет общего роста инвестиций с течением времени
    # cumulative_returns_df = (1 + returns_df).cumprod()
    # Так как у нас логарифмическая доходность, то расчет проще через экспоненту:
    cumulative_returns_df = np.exp(returns_df.cumsum())
    # cumulative_returns_df начинает с 1.0 на первый день
    
    print(f"Расчет кумулятивной доходности завершен. Размерность DF кумулятивной доходности (широкий формат): {cumulative_returns_df.shape}")
    
    return returns_df, cumulative_returns_df
# investment_analysis/data_processor.py (добавляем новую функцию в конец файла)

# ... (импорты и предыдущие функции create_master_dataset, calculate_metrics) ...

def calculate_performance_metrics(returns_df, risk_free_rate=0.0):
    """
    Рассчитывает ключевые показатели эффективности за весь период: 
    Годовая доходность, годовая волатильность, коэффициент Шарпа, корреляция.
    """
    print("\nРасчет ключевых показателей эффективности...")
    
    # Годовая доходность (средняя дневная * 252 дня)
    annual_return = returns_df.mean() * 252
    
    # Годовая волатильность (стандартное отклонение дневной доходности * sqrt(252))
    annual_volatility = returns_df.std() * np.sqrt(252)
    
    # Коэффициент Шарпа (Sharpe Ratio)
    # Формула: (Годовая доходность - Безрисковая ставка) / Годовая волатильность
    # Используем безрисковую ставку 0% для простоты (можно заменить на ставку по гос. облигациям)
    sharpe_ratio = (annual_return - risk_free_rate) / annual_volatility
    
    # Матрица корреляции
    correlation_matrix = returns_df.corr()
    
    # Объединяем основные метрики в один DataFrame для красивого вывода
    metrics_df = pd.DataFrame({
        'Год. доходность': annual_return,
        'Год. волатильность': annual_volatility,
        'Коэф. Шарпа': sharpe_ratio
    }).transpose() # Транспонируем, чтобы тикеры были столбцами

    print("Расчет показателей завершен.")
    return metrics_df, correlation_matrix

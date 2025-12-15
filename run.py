# run.py
import numpy as np
import pandas as pd
from data_loader import load_data
from data_processor import create_master_dataset, calculate_metrics, calculate_performance_metrics
from datetime import datetime, timedelta
from visualizer import visualize_returns # Импортируем новую функцию

# --- Основная логика программы ---
if __name__ == "__main__":
    print("Проект анализа инвестиций запущен.")
    
    tickers = ['AAPL', 'MSFT', 'NVDA', '^GSPC', '^DJI']
    
    # Определяем период анализа динамически (последние 3 года до сегодняшней даты)
    end_date_dt = datetime.now() - timedelta(days=3)
    start_date_dt = end_date_dt - timedelta(days=1 * 30)
    
    START_DATE = start_date_dt.strftime('%Y-%m-%d')
    END_DATE = end_date_dt.strftime('%Y-%m-%d')
    
    print(f"Период анализа: с {START_DATE} по {END_DATE}")

    try:
        # Передаем именованные аргументы start_date и end_date
        data_frames_dict = load_data(tickers, start_date=START_DATE, end_date=END_DATE)
        print("\nПервые 5 строк data_frames_dict['AAPL']:")
        print(data_frames_dict['AAPL'].head())
        print("\nПоследние 5 строк data_frames_dict['AAPL']:")
        print(data_frames_dict['AAPL'].tail())

        print("\nПервые 5 строк data_frames_dict['NVDA']:")
        print(data_frames_dict['NVDA'].head())
        print("\nПоследние 5 строк data_frames_dict['NVDA']:")
        print(data_frames_dict['NVDA'].tail())
        data_frames_dict_dic = {}
        data_frames_dict_dic = data_frames_dict
        print("\nвесь  строк data_frames_dict:")
        print(data_frames_dict_dic)
        if not data_frames_dict:
            print("Ошибка: Нет загруженных данных для обработки. Выполнение остановлено.")
        else:
            print(f"Данные успешно загружены и отфильтрованы для {list(data_frames_dict.keys())}")
            
            # Шаг 2: Обработка и объединение данных
            master_data_df = create_master_dataset(data_frames_dict, tickers)
            
            print("\nПервые 5 строк master_data_df:")
            print(master_data_df.head())
            print("\nПоследние 5 строк master_data_df:")
            print(master_data_df.tail())
            if master_data_df.empty:
                print("Ошибка: Мастер-датасет пуст после объединения и обработки. Выполнение остановлено.")
            else:
                # Шаг 3: Расчет доходности
                
                returns_df, cumulative_returns_df = calculate_metrics(master_data_df)

                print("\nПервые 5 строк DataFrame доходностей:")
                print(returns_df.head())
                print("\nПоследние 5 строк DataFrame доходностей:")
                print(returns_df.tail())
                

                print("\nПервые 5 строк DataFrame кумулятивной доходностей:")
                print(cumulative_returns_df.head())
                print("\nПоследние 5 строк DataFrame кумулятивной доходностей:")
                print(cumulative_returns_df.tail())
                """
                # --- Расчет ключевых метрик за весь период (как мы договаривались ранее) ---
                annual_volatility = returns_df.std() * np.sqrt(252)
                correlation_matrix = returns_df.corr()

                print("\n--- Годовая волатильность (риск) ---")
                print(annual_volatility)
                print("\n--- Матрица корреляции ---")
                print(correlation_matrix)
                """
                # 4. Расчет сводных показателей эффективности (наш дашборд в консоли)
                performance_df, correlation_matrix = calculate_performance_metrics(returns_df)

                print("\n--- СВОДНЫЙ ДАШБОРД (Ключевые показатели) ---")
                # Используем to_string для красивого форматирования в консоли
                print(performance_df.to_string(float_format="{:.2%}".format))
    
                print("\n--- Матрица корреляции ---")
                print(correlation_matrix.to_string(float_format="{:.2f}".format))
    
                # 4. Визуализация (вызываем функцию из отдельного модуля)
                visualize_returns(cumulative_returns_df)

    except Exception as e:
        print(f"Произошла критическая ошибка в основном потоке выполнения: {e}")

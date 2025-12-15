# investment_analysis/visualizer.py

import matplotlib.pyplot as plt

def visualize_returns(cumulative_returns_df):
    """
    Визуализирует кумулятивную доходность активов.
    Принимает DataFrame кумулятивной доходности в широком формате.
    """
    print("\n--- Построение графика кумулятивной доходности в visualizer.py ---")
    
    plt.figure(figsize=(12, 6))
    
    for column in cumulative_returns_df.columns:
        plt.plot(cumulative_returns_df.index, cumulative_returns_df[column], label=column)
        
    plt.title('Кумулятивная доходность активов за период анализа')
    plt.xlabel('Дата')
    plt.ylabel('Накопленный рост (начиная с 1.0)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    
    # Сохраняем график в файл (опционально, полезно для отчетов)
    plt.savefig('cumulative_returns_plot.png') 
    print("График сохранен в файл cumulative_returns_plot.png")
    
    # Показываем график пользователю
    plt.show() 

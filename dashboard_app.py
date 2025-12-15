# investment_analysis/dashboard_app.py

import dash
from dash import dcc, html, dash_table
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta # Импортируем datetime и timedelta

# Импортируем наши функции для получения данных и метрик
from data_loader import load_data
from data_processor import create_master_dataset, calculate_metrics, calculate_performance_metrics

# --- 1. Динамическое определение периода анализа ---

# Определяем период анализа динамически 
# (например, последние 30 дней от даты 3 дня назад, чтобы избежать проблем с выходными и праздниками)

end_date_dt = datetime.now() - timedelta(days=3)
# Анализируем последний 1 месяц (30 дней)
start_date_dt = end_date_dt - timedelta(days=5*365) 

START_DATE = start_date_dt.strftime('%Y-%m-%d')
END_DATE = end_date_dt.strftime('%Y-%m-%d')

tickers = ['AAPL', 'MSFT', 'NVDA', '^GSPC', '^DJI']

print(f"Период анализа: с {START_DATE} по {END_DATE}")

# --- 2. Загрузка и обработка данных ---

data_frames_dict = load_data(tickers, START_DATE, END_DATE)
master_data_df = create_master_dataset(data_frames_dict, tickers)
returns_df, cumulative_returns_df = calculate_metrics(master_data_df)
performance_df, correlation_matrix = calculate_performance_metrics(returns_df)

# --- 3. Создание визуализаций для дашборда ---

def create_cumulative_returns_plot(df_cum_returns):
    fig = go.Figure()
    for col in df_cum_returns.columns:
        fig.add_trace(go.Scatter(x=df_cum_returns.index, y=df_cum_returns[col], mode='lines', name=col))
    fig.update_layout(title='Кумулятивная доходность активов', xaxis_title='Дата', yaxis_title='Рост капитала (x)', legend_title='Тикер')
    return fig

# --- 4. Сборка Dash приложения ---

app = dash.Dash(__name__)

app.layout = html.Div(children=[
    html.H1(children='Инвестиционный Дашборд'),

    # Обновляем отображение периода в HTML
    html.Div(children=f"Период анализа: с {START_DATE} по {END_DATE}"),

    html.Div(children=[
        dcc.Graph(
            id='cumulative-returns-graph',
            figure=create_cumulative_returns_plot(cumulative_returns_df)
        )
    ]),

    html.H2(children='Ключевые показатели эффективности (Годовые)'),
    
    dash_table.DataTable(
        id='performance-table',
        columns=[{"name": i, "id": i} for i in performance_df.reset_index().columns],
        data=performance_df.reset_index().to_dict('records'),
        style_table={'overflowX': 'auto'},
        style_cell={'textAlign': 'left', 'padding': '5px'},
    ),
    
    html.H2(children='Матрица корреляции'),
    
    dash_table.DataTable(
        id='correlation-table',
        columns=[{"name": i, "id": i} for i in correlation_matrix.reset_index().columns],
        data=correlation_matrix.reset_index().to_dict('records'),
        style_table={'overflowX': 'auto'},
        style_cell={'textAlign': 'left', 'padding': '5px'},
    ),
])

if __name__ == '__main__':
    #app.run_server(debug=True)
    app.run(debug=True)

from airflow import DAG
from airflow.operators.python import PythonOperator 
from datetime import datetime, timedelta
import requests
import json 
import pandas as pd

def extract_crypto_data(ti):
    url = "https://coingecko.com"
    params = {
        "vs_currency": "usd",
        "ids": "bitcoin,ethereum,cardano",
        "order": "market_cap_desc"
    }
    response = requests.get(url, params=params)
    data = response.json()

    output_path = '/tmp/crypto_data.json'
    with open(output_path, 'w') as f:
        json.dump(data, f)

    ti.xcom_push(key='raw_data_path', value=output_path)

def transform_to_csv(ti):

    input_path = ti.xcom_pull(key='raw_data_path', task_ids='extract_step')

    with open(input_path, 'r') as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    df = df[['id', 'symbol', 'current_price', 'market_cap', 'last_updated']]

    csv_path = f'/tmp/crypto_prices_{datetime.now().strftime("%Y%m%d_%H%M")}.csv'
    df.to_csv(csv_path, index=False)
    print(f'Файл успешно сохранени: {csv_path}')

with DAG(
    dag_id = 'crypto_etl_api_to_csv', 
    start_date=datetime(2023, 1, 1), 
    schedule='@hourly', 
    catchup=False,
    default_args={
        'retries': 2,
        'retry_delay': timedelta(minutes=5)
    }
)  as dag:
    
    extract_task = PythonOperator(
        task_id='extract_step', 
        python_callable=extract_crypto_data
    )

    transform_task = PythonOperator(
        task_id = 'transform_step', 
        python_callable=transform_to_csv
    )

    extract_task >> transform_task

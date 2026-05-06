# Crypto ETL Pipeline 🚀

Репозиторий содержит ETL-систему (Extract, Transform, Load) для сбора и обработки данных криптовалютного рынка. Проект автоматизирован с помощью **Apache Airflow** и развернут в **Docker**.

## 🛠 Технологический стек
*   **Python** — логика обработки данных.
*   **Apache Airflow** — оркестрация задач и расписание.
*   **Docker & Docker Compose** — контейнеризация всей инфраструктуры.
*   **PostgreSQL** — база данных для хранения метаданных Airflow и (опционально) результатов обработки.

## 📁 Структура репозитория
*   `dags/` — описание DAG-файлов (Directed Acyclic Graphs) с логикой пайплайнов.
*   `docker-compose.yaml` — конфигурация сервисов: Airflow Webserver, Scheduler, Worker и Database.
*   `.gitignore` — стандартные исключения для Python и Docker окружения.

## 🚀 Быстрый старт

### Требования
*   Установленный [Docker](https://docker.com)
*   [Docker Compose](https://docker.com)

### Запуск проекта
1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com
   cd crypto_etl
   ```

2. Запустите инфраструктуру:
   ```bash
   docker-compose up -d
   ```

3. Откройте веб-интерфейс Airflow:
   Перейдите по адресу [http://localhost:8080](http://localhost:8080) в вашем браузере.
   *Данные для входа по умолчанию (если не изменены):*
   - **Login:** `airflow`
   - **Password:** `airflow`

## ⚙️ Функционал
*   Автоматический сбор данных о котировках криптовалют.
*   Трансформация сырых данных в структурированный вид.
*   Мониторинг выполнения задач через UI Airflow.

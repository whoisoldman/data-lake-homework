# 🚚 Data Lake Homework — Lambda Architecture for Courier Logistics

## 📘 Описание

Учебный проект по теме **«Основы архитектуры хранения и обработки больших данных»**.
Цель — продемонстрировать простую реализацию *Lambda-архитектуры* для компании,
занимающейся грузоперевозками и логистикой.

Система обрабатывает телеметрию от курьеров (координаты, скорость, фото, количество посылок)
в двух направлениях:
1. **Потоковая обработка (Speed Layer)** — данные обрабатываются в реальном времени.
2. **Пакетная обработка (Batch Layer)** — «сырые» события сохраняются в Data Lake.

---
## 🗺️ Архитектура проекта (vision)

![Architecture Overview](notes/architecture.png)
---

## 🧩 Архитектура проекта (description)
```
[ Курьер / IoT ]
       │
       ▼
   MQTT (Mosquitto)
       │
       ▼
   Benthos Stream Processor
     ├── → ClickHouse  (Data Warehouse / аналитика)
     └── → MinIO       (Data Lake / сырые JSON)
```

**Основная идея:**
- потоковая часть обеспечивает мгновенные данные о движении курьеров;
- пакетная часть хранит историю в MinIO для последующего анализа (DWH или ML-задач).

---

## ⚙️ Используемые технологии

| Компонент | Назначение | Выбранная альтернатива |
|------------|-------------|-------------------------|
| **Mosquitto** | MQTT брокер, приём телеметрии от курьеров | Замена Kafka |
| **Benthos** | Потоковая обработка, маршрутизация данных | Замена Spark Streaming / Flink |
| **ClickHouse** | Хранилище аналитических данных (DWH) | Замена Hadoop HDFS + Hive |
| **MinIO** | Объектное S3-хранилище (Data Lake) | Замена Amazon S3 / HDFS |
| **Python (paho-mqtt)** | Генерация и публикация тестовой телеметрии | — |

---

## 🧰 Структура проекта
```
data-lake-homework/
├── config/
│   ├── benthos/benthos.yaml        # Конфигурация потоков
│   ├── clickhouse/init.sql         # Создание таблиц и прав
│   ├── mc/entrypoint.sh            # Автоматическое создание бакета MinIO
│   └── mosquitto/mosquitto.conf    # Конфигурация MQTT
├── scripts/send_data.py            # Генератор телеметрии
├── docker-compose.yml              # Оркестрация всех сервисов
├── requirements.txt                # Python-зависимости
├── .gitignore
├── README.md                       # Документация (текущий файл)
└── notes/                          # Краткий отчёт по архитектуре
    ├── architecture.pn
    └── report.txt
```
---

## 🚀 Быстрый старт

1. **Запуск всех контейнеров**
   ```bash
   docker compose up -d
   ```

2. **Активация виртуального окружения**
   ```bash
   source .venv/bin/activate
   ```

3. **Отправка тестовой телеметрии**
   ```bash
   ./scripts/send_data.py
   ```

4. **Проверка записей в ClickHouse**
   ```bash
   curl -u demo:demo123      "http://localhost:8123/?query=SELECT%20count()%20FROM%20logistics.telemetry%20FORMAT%20JSON"
   ```

5. **Проверка файлов в MinIO**
   - Откройте [http://localhost:9001](http://localhost:9001)
     Пользователь: **minioadmin**
     Пароль: **minioadmin123**
   - Перейдите в бакет `raw` и убедитесь, что появились JSON-файлы.

---

## 🧪 Проверено

- Потоковая обработка (`MQTT → Benthos → ClickHouse`) — ✅ работает, данные вставляются.
- Пакетная обработка (`Benthos → MinIO`) — ✅ JSON сохраняются в бакете `raw`.
- Записи в ClickHouse: **11 строк** (на момент теста).

---

## 🧮 Архитектурная модель

| Слой | Инструменты | Назначение |
|------|--------------|------------|
| **Ingestion** | Mosquitto | Получение телеметрии от курьеров |
| **Processing (Speed Layer)** | Benthos → ClickHouse | Аналитика и визуализация в реальном времени |
| **Storage (Batch Layer)** | Benthos → MinIO | Хранение исходных данных для ML и отчётов |
| **Serving Layer** | ClickHouse SQL | Дашборды, BI, Power BI и т.п. |

---

## 📚 Дополнительные пояснения

- **Почему не Kafka, Redis и Neo4j:**
  Задание требовало альтернативные решения — поэтому выбраны лёгкие open-source инструменты,
  не попавшие в список на слайде лекции.

- **Формат данных:** JSONEachRow для ClickHouse и JSON-файлы в MinIO.
- **Возможности расширения:**
  - добавить DuckDB или Spark для пакетной аналитики;
  - реализовать API для дашбордов BI.

---

## 🧾 Автор и источник

Выполнено в рамках курса: *«Основы работы с большими данными»*
Автор: **whoisoldman**
GitHub: [https://github.com/whoisoldman/data-lake-homework](https://github.com/whoisoldman/data-lake-homework)

# Отчёт о потреблении кофе

CLI-скрипт для обработки CSV-файлов с данными о подготовке студентов к экзаменам и формирования отчёта по медианным тратам на кофе.

## Запуск

Пример запуска из корня репозитория:

```bash
python main.py --files examples/data1.csv examples/data2.csv --report median-coffee
```

Либо через пакет:

```bash
python -m coffee_reports --files examples/data1.csv --report median-coffee
```

Отчёт печатается в консоль в виде таблицы. Формат CSV соответствует примеру из задания.


# YouTube CLI Reports

CLI-приложение для анализа метрик YouTube-видео из CSV файлов.


## Описание

Приложение обрабатывает CSV файлы с метриками видео и формирует отчёты.

На данный момент реализован отчёт:
- clickbait — видео с высоким CTR и низким удержанием


## Условия отчёта clickbait

Видео попадают в отчёт, если:

- CTR > 15
- retention_rate < 40

Результат сортируется по CTR (по убыванию)


## Архитектура 

Проект построен так, чтобы легко добавлять новые отчёты через registry.

```
app/
-----main.py
-----cli.py
-----csv_reader.py
-----models.py
-----reports/
------------base.py
------------clickbait.py
------------registry.py
tests/
sample_data/
```


## Зависимости

- tabulate
- pytest
---


## Пример вывода
```
+------------------------------+-------+------------------+
| title                        | ctr   | retention_rate   |
+------------------------------+-------+------------------+
| Example video                | 22.5  | 28               |
+------------------------------+-------+------------------+
```

## Установка

```bash
pip install -r requirements.txt
```

## Запуск 
```bash
python -m app.main --files sample_data/stats1.csv sample_data/stats2.csv --report clickbait
```

## Тесты
pytest

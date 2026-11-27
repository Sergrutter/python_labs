# Лабораторная работа 9

## Задание 1. CRUD-функции для CSV

Реализованы функции создания хранилища, чтения и записи студентов, добавления, просмотра, поиска, обновления и удаления записей.

Код: [group.py](group.py)

## Задание 2. Консольная утилита

Реализованы команды `add`, `list`, `find`, `remove` и `update` с помощью `argparse`.

Код: [cli_students.py](cli_students.py)

## Сценарий проверки

```powershell
python -m src.lab09.cli_students add --fio "Иванов Иван Иванович" --birthdate 2007-10-10 --group "БИВТ-26-6-1" --gpa 4.3
python -m src.lab09.cli_students list
python -m src.lab09.cli_students list --sort gpa
python -m src.lab09.cli_students find --q Иван
python -m src.lab09.cli_students update --fio "Иванов Иван Иванович" --gpa 4.6
python -m src.lab09.cli_students remove --fio "Иванов Иван Иванович"
```

Скриншоты находятся в `../../images/lab09/`.

## Вывод

Реализовано CSV-хранилище студентов с CRUD-операциями и консольным интерфейсом.

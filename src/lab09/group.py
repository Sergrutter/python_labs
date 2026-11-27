
import csv
from pathlib import Path

from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        with path.open('w', encoding='utf-8', newline='') as f:
            csv.writer(f).writerow(HEADER)


def load_students(path):
    ensure_storage(path)

    with Path(path).open('r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None or list(reader.fieldnames) != list(HEADER):
            raise ValueError(
                f'Неверный заголовок CSV: ожидалось {",".join(HEADER)}'
            )

        rows = []

        for row in reader:
            if None in row or any(row[field] is None for field in HEADER):
                raise ValueError('Некорректная строка CSV')

            row['gpa'] = float(row['gpa'])
            rows.append(student_from_dict(row))

    return rows


def save_students(path, students):
    ensure_storage(path)

    with Path(path).open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)


def list_students(path, sort_by=None):
    rows = load_students(path)

    if sort_by is None:
        return rows

    if sort_by == 'fio':
        return sorted(rows, key=lambda r: r['fio'])

    if sort_by == 'gpa':
        return sorted(rows, key=lambda r: r['gpa'])

    raise ValueError(f'Неизвестное значение sort_by: {sort_by!r}')


def add_student(path, student):
    student = student_from_dict(student)
    rows = load_students(path)
    rows.append(student)
    save_students(path, rows)


def find_students(path, substr):
    rows = load_students(path)
    s = substr.lower()

    return [r for r in rows if s in r['fio'].lower()]


def remove_student(path, fio):
    rows = load_students(path)
    kept = [r for r in rows if r['fio'] != fio]
    removed = len(rows) - len(kept)

    if removed:
        save_students(path, kept)

    return removed


def update_student(path, fio, **fields):
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(f'Неизвестное поле: {key}')

    if 'gpa' in fields:
        fields['gpa'] = float(fields['gpa'])

    rows = load_students(path)

    for i, r in enumerate(rows):
        if r['fio'] == fio:
            new = {**r, **fields}
            validate_student(new)
            rows[i] = new
            save_students(path, rows)
            return True

    return False

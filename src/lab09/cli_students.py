import argparse
import json
import sys

from src.lab08.models import format_student
from src.lab09.group import add_student, find_students, list_students, remove_student, update_student

DEFAULT_DB = "data/lab09/students.csv"


def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--db", default=DEFAULT_DB, help="путь к CSV-хранилищу")

    parser = argparse.ArgumentParser(description="CRUD над students.csv")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", parents=[common], help="добавить студента")
    p_add.add_argument("--fio", required=True)
    p_add.add_argument("--birthdate", required=True)
    p_add.add_argument("--group", required=True)
    p_add.add_argument("--gpa", required=True, type=float)

    p_list = sub.add_parser("list", parents=[common], help="вывести список")
    p_list.add_argument("--sort", choices=["fio", "gpa"])

    p_find = sub.add_parser("find", parents=[common], help="поиск по ФИО")
    p_find.add_argument("--q", required=True, help="подстрока")

    p_rm = sub.add_parser("remove", parents=[common], help="удалить по ФИО")
    p_rm.add_argument("--fio", required=True)

    p_up = sub.add_parser("update", parents=[common], help="обновить поля")
    p_up.add_argument("--fio", required=True)
    p_up.add_argument("--gpa", type=float)
    p_up.add_argument("--group")
    p_up.add_argument("--birthdate")

    return parser


def run(args):
    if args.cmd == "add":
        student = {
            "fio": args.fio,
            "birthdate": args.birthdate,
            "group": args.group,
            "gpa": float(args.gpa),
        }
        add_student(args.db, student)
        print("Студент добавлен")

    elif args.cmd == "list":
        for s in list_students(args.db, args.sort):
            print(format_student(s))

    elif args.cmd == "find":
        for s in find_students(args.db, args.q):
            print(format_student(s))

    elif args.cmd == "remove":
        print(f"Удалено записей: {remove_student(args.db, args.fio)}")

    elif args.cmd == "update":
        fields = {}
        if args.gpa is not None:
            fields["gpa"] = float(args.gpa)
        if args.group is not None:
            fields["group"] = args.group
        if args.birthdate is not None:
            fields["birthdate"] = args.birthdate
        if not fields:
            raise ValueError("Укажите хотя бы одно поле для обновления")
        if update_student(args.db, args.fio, **fields):
            print("Запись обновлена")
        else:
            print("Студент не найден")


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        run(args)
    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
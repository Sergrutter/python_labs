import timeit
from collections import deque
from pathlib import Path

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


OUTPUT_PATH = Path('data/lab10/bench.csv')


def bench_queue(n):
    def list_queue():
        q = list(range(n))

        for _ in range(n):
            q.pop(0)

    def deque_queue():
        q = deque(range(n))

        for _ in range(n):
            q.popleft()

    t_list = timeit.timeit(list_queue, number=1)
    t_deque = timeit.timeit(deque_queue, number=1)

    return t_list, t_deque


def bench_insert(n):
    def list_insert():
        values = []

        for i in range(n):
            values.insert(0, i)

    def linked_insert():
        head = None

        for i in range(n):
            head = ll_prepend(head, i)

    t_list = timeit.timeit(list_insert, number=1)
    t_linked = timeit.timeit(linked_insert, number=1)

    return t_list, t_linked


def main():
    rows = []

    print(f'{"Операция":<20} {"n":<10} {"list":<15} {"deque/ll":<15} {"Разница"}')

    for n in (10000, 100000):
        t_list, t_deque = bench_queue(n)
        ratio = t_list / t_deque

        print(
            f'{"Очередь":<20} {n:<10} '
            f'{t_list:<15.6f} {t_deque:<15.6f} {ratio:.2f}x'
        )

        rows.append(('queue', n, 'list', t_list, 1))
        rows.append(('queue', n, 'deque', t_deque, round(ratio, 2)))

        t_list, t_linked = bench_insert(n)
        ratio = t_list / t_linked

        print(
            f'{"Вставка в начало":<20} {n:<10} '
            f'{t_list:<15.6f} {t_linked:<15.6f} {ratio:.2f}x'
        )

        rows.append(('insert', n, 'list', t_list, 1))
        rows.append(('insert', n, 'linked_list', t_linked, round(ratio, 2)))

    write_csv(
        rows,
        OUTPUT_PATH,
        header=('task', 'n', 'implementation', 'seconds', 'ratio'),
    )


if __name__ == '__main__':
    main()

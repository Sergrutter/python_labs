
from collections import deque


def stack_push(st, item):
    st.append(item)


def stack_pop(st):
    if not st:
        raise IndexError('Стек пуст')
    return st.pop()


def stack_peek(st):
    if not st:
        return None
    return st[-1]


def stack_is_empty(st):
    return len(st) == 0


def queue_enqueue(q, item):
    q.append(item)


def queue_dequeue(q):
    if not q:
        raise IndexError('Очередь пуста')
    return q.popleft()


def queue_peek(q):
    if not q:
        return None
    return q[0]


def queue_is_empty(q):
    return len(q) == 0


def is_balanced(s):
    st = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{',
    }

    for ch in s:
        if ch in '([{':
            stack_push(st, ch)

        elif ch in ')]}':
            if stack_is_empty(st):
                return False

            if stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)

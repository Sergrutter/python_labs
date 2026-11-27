class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values):
    head = None

    for value in reversed(values):
        head = Node(value, head)

    return head


def ll_to_list(head):
    values = []
    cur = head

    while cur is not None:
        values.append(cur.value)
        cur = cur.next

    return values


def ll_length(head):
    length = 0
    cur = head

    while cur is not None:
        length += 1
        cur = cur.next

    return length


def ll_prepend(head, value):
    return Node(value, head)


def ll_append(head, value):
    new = Node(value)

    if head is None:
        return new

    cur = head

    while cur.next is not None:
        cur = cur.next

    cur.next = new
    return head


def ll_insert(head, idx, value):
    if idx < 0 or idx > ll_length(head):
        raise IndexError('Индекс вне диапазона')

    if idx == 0:
        return ll_prepend(head, value)

    cur = head

    for _ in range(idx - 1):
        cur = cur.next

    cur.next = Node(value, cur.next)
    return head


def ll_remove(head, value):
    if head is None:
        raise ValueError('Значение не найдено')

    if head.value == value:
        return head.next

    cur = head

    while cur.next is not None:
        if cur.next.value == value:
            cur.next = cur.next.next
            return head

        cur = cur.next

    raise ValueError('Значение не найдено')


def ll_reverse(head):
    prev = None
    cur = head

    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev


def ll_repr(head):
    values = []
    cur = head

    while cur is not None:
        values.append(f'[{cur.value}]')
        cur = cur.next

    if not values:
        return 'None'

    return ' -> '.join(values) + ' -> None'

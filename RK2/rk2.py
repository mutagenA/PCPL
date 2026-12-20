from operator import itemgetter


class Composition:
    def __init__(self, id, title, duration, orch_id):
        self.id = id
        self.title = title
        self.duration = duration
        self.orch_id = orch_id


class Orchestra:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class CompOrch:
    def __init__(self, orch_id, comp_id):
        self.orch_id = orch_id
        self.comp_id = comp_id


def get_one_to_many(comps, orchs):
    return [(c.title, c.duration, o.name)
            for o in orchs
            for c in comps
            if c.orch_id == o.id]


def get_many_to_many(comps, orchs, links):
    temp = [(o.name, l.comp_id)
            for o in orchs
            for l in links
            if o.id == l.orch_id]
    return [(c.title, c.duration, orch_name)
            for orch_name, comp_id in temp
            for c in comps
            if c.id == comp_id]


def task1(comps, orchs):
    """Вернуть произведения на кириллическую «А» и их оркестры."""
    return [
        (title, name)
        for title, _, name in get_one_to_many(comps, orchs)
        if title.startswith('А')
    ]


def task2(comps, orchs):
    """Вернуть оркестры и минимальные длительности по возрастанию."""
    minimums = {}
    for _, duration, name in get_one_to_many(comps, orchs):
        minimums[name] = min(minimums.get(name, duration), duration)

    results = [(o.name, minimums[o.name]) for o in orchs if o.name in minimums]
    return sorted(results, key=itemgetter(1))


def task3(comps, orchs, links):
    """Вернуть все связи «произведение — оркестр» по названию произведения."""
    pairs = (
        (title, name)
        for title, _, name in get_many_to_many(comps, orchs, links)
    )
    return sorted(pairs, key=itemgetter(0))


def main():
    orchestras = [
        Orchestra(1, 'Симфонический оркестр'),
        Orchestra(2, 'Камерный оркестр'),
        Orchestra(3, 'Струнный оркестр'),
        Orchestra(4, 'Духовой оркестр'),
    ]
    compositions = [
        Composition(1, 'Адажио соль минор', 9, 3),
        Composition(2, 'Аве Мария', 6, 2),
        Composition(3, 'Болеро', 15, 1),
        Composition(4, 'Времена года', 42, 2),
        Composition(5, 'Шехеразада', 45, 1),
        Composition(6, 'Арлезианка', 17, 1),
    ]
    comps_orchs = [
        CompOrch(1, 3), CompOrch(1, 5), CompOrch(1, 6),
        CompOrch(2, 2), CompOrch(2, 4), CompOrch(2, 1),
        CompOrch(3, 1), CompOrch(3, 2),
        CompOrch(4, 3), CompOrch(4, 6),
    ]

    print('Задание В1')
    for title, orch in task1(compositions, orchestras):
        print(f'  {title} — {orch}')

    print('\nЗадание В2')
    for orch, min_dur in task2(compositions, orchestras):
        print(f'  {orch}: {min_dur} мин')

    print('\nЗадание В3')
    for title, orch in task3(compositions, orchestras, comps_orchs):
        print(f'  {title} — {orch}')


if __name__ == '__main__':
    main()

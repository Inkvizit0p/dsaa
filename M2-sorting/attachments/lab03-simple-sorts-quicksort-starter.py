from __future__ import annotations
import argparse
import random
import statistics
import sys
import time
import traceback
# 1. Простые сортировки со счётчиками
def bubble_sort(a: list, key=None) -> tuple[list, int, int]:
    """Сортировка пузырьком"""
    if key is None:
        key = lambda x: x
    len_arr = len(a)
    b = 0
    c = 0#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ЛР 3. Простые сортировки и QuickSort с рандомизацией — стартовая заготовка.

Заготовка — это каркас, а не решение: заполните все TODO самостоятельно
в соответствии с КИМ-03 и правилами использования генеративного ИИ
(docs/ai-verification.md).

Запуск: python lab03-simple-sorts-quicksort-starter.py --variant N
"""
from __future__ import annotations

import argparse
import random
import statistics
import sys
import time
import traceback

# ---------------------------------------------------------------------------
# 1. Простые сортировки со счётчиками (сортируют КОПИЮ входа, вход не меняют)
#    Каждая функция возвращает кортеж: (отсортированный список,
#    число сравнений ключей, число обменов/перемещений элементов).
# ---------------------------------------------------------------------------


def bubble_sort(a: list, key=None) -> tuple[list, int, int]:
    """Сортировка пузырьком. Ожидаемая сложность: O(n^2) (обосновать в отчёте).

    Подсказка: досрочный выход, если за проход не было ни одного обмена, —
    именно он даёт лучший случай на упорядоченном входе.
    """
    if key is None:
        key = lambda x: x
    len_arr = len(a)
    b = 0
    c = 0
    while len_arr != 0:
        max_index = 0
        for i in range(1, len_arr):
            b += 1
            if key(a[i - 1]) > key(a[i]):
                a[i - 1], a[i] = a[i], a[i - 1]
                max_index = i
                c += 1
        len_arr = max_index
    return a, b, c


def insertion_sort(a: list, key=None) -> tuple[list, int, int]:
    """Сортировка вставками. Лучший случай O(n), худший O(n^2) (обосновать в отчёте)."""
    if key is None:
        key = lambda x: x
    b = 0
    c = 0
    for i in range(1, len(a)):
        j = i
        while j > 0:
            b += 1
            if key(a[j - 1]) > key(a[j]):
                a[j - 1], a[j] = a[j], a[j - 1]
                c += 1
                j -= 1
            else:
                break
    return a, b, c


def selection_sort(a: list, key=None) -> tuple[list, int, int]:
    """Сортировка выбором. Ожидаемая сложность: O(n^2) (почему не зависит от входа?)."""
    if key is None:
        key = lambda x: x
    b = 0
    c = 0
    for i in range(len(a)):
        min_index = i
        for j in range(i + 1, len(a)):
            b += 1
            if key(a[min_index]) > key(a[j]):
                min_index = j
        if min_index != i:
            a[i], a[min_index] = a[min_index], a[i]
            c += 1
    return a, b, c

# ---------------------------------------------------------------------------
# 2. QuickSort с рандомизированным опорным элементом
# ---------------------------------------------------------------------------


def quick_sort(a: list, rng: random.Random | None = None, key=None) -> list:
    """QuickSort с выбором опорного через rng.randrange.
    Возвращает новый список.
    Ожидаемая сложность: в среднем O(n log n), в худшем случае O(n^2)
    (обосновать в отчёте, объяснить роль рандомизации).
    rng передаётся снаружи, чтобы запуск был воспроизводим по seed варианта.
    """
    if rng is None:
        rng = random.Random()
    if key is None:
        key = lambda x: x

    # Создаём копию, чтобы не изменять исходный список a
    res = a.copy()

    def _partition(lo: int, hi: int) -> int:
        # Выбираем случайный индекс опорного элемента в полуинтервале [lo, hi)
        pivot_idx = rng.randrange(lo, hi)
        pivot = key(res[pivot_idx])

        # Перемещаем опорный элемент в конец рабочего диапазона (hi - 1)
        res[pivot_idx], res[hi - 1] = res[hi - 1], res[pivot_idx]

        # Разбиение Ломуто
        store_idx = lo
        for i in range(lo, hi - 1):
            if key(res[i]) < pivot:
                res[store_idx], res[i] = res[i], res[store_idx]
                store_idx += 1

        # Возвращаем опорный элемент на его финальную позицию
        res[store_idx], res[hi - 1] = res[hi - 1], res[store_idx]
        return store_idx

    def _quicksort(lo: int, hi: int) -> None:
        # Полуинтервал [lo, hi): сортируем, пока в подмассиве >= 2 элементов
        if hi - lo > 1:
            p = _partition(lo, hi)
            _quicksort(lo, p)
            _quicksort(p + 1, hi)

    _quicksort(0, len(res))
    return res



# ---------------------------------------------------------------------------
# 3. Демонстрация стабильности на парах (ключ, метка)
# ---------------------------------------------------------------------------


def stability_demo() -> None:
    """Показать, какие из четырёх сортировок стабильны.

    План: взять массив пар (ключ, метка) с повторяющимися ключами, например
    [(2, "a"), (1, "b"), (2, "c"), (1, "d")], отсортировать каждой сортировкой
    по ключу (сравнение только по p[0]!) и напечатать порядок меток при равных
    ключах. Вывод о стабильности каждой сортировки включить в отчёт.
    """
    pairs = [(2, "a"), (1, "b"), (2, "c"), (1, "d"), (3, "e"), (2, "f")]
    key_first = lambda p: p[0]
    expected = "bdacfe"  # стабильный порядок меток

    def labels_of(sorted_pairs: list) -> str:
        return "".join(p[1] for p in sorted_pairs)

    print("\nstability_demo (порядок меток при равных ключах):")
    print(f"  исходный порядок меток: {labels_of(pairs)}")
    print(f"  стабильный порядок был бы: {labels_of(sorted(pairs, key=key_first))}")

    stable_flag = []
    for name, fn in (
        ("bubble_sort", bubble_sort),
        ("insertion_sort", insertion_sort),
        ("selection_sort", selection_sort),
    ):
        res = fn(list(pairs), key=key_first)[0]
        stable = labels_of(res) == expected
        stable_flag.append((name, stable))
        print(f"  {name:<14} -> {labels_of(res)}  {'стабильна' if stable else 'НЕ стабильна'}")

    res = quick_sort(pairs, random.Random(0), key=key_first)
    stable = labels_of(res) == expected
    stable_flag.append(("quick_sort", stable))
    print(f"  {'quick_sort':<14} -> {labels_of(res)}  {'стабильна' if stable else 'НЕ стабильна'}")
    print("  вывод: пузырёк и вставки стабильны; выбор и QuickSort — нет.")


# ---------------------------------------------------------------------------
# 4. Классы входов (данные по варианту, детерминированно по seed)
# ---------------------------------------------------------------------------


def make_inputs(n: int, seed: int) -> dict[str, list[int]]:
    """Три класса входов размера n: упорядоченный, случайный, обратный."""
    rng = random.Random(seed + n)  # свой поток для каждого размера
    data = [rng.randint(-1_000_000, 1_000_000) for _ in range(n)]
    return {
        "упорядоченный": sorted(data),
        "случайный": data,
        "обратный": sorted(data, reverse=True),
    }


# ---------------------------------------------------------------------------
# 5. Верификация (шаги 1–3 методики docs/ai-verification.md)
# ---------------------------------------------------------------------------

ALGORITHMS = {
    "bubble_sort": lambda a: bubble_sort(a)[0],
    "insertion_sort": lambda a: insertion_sort(a)[0],
    "selection_sort": lambda a: selection_sort(a)[0],
    "quick_sort": lambda a: quick_sort(a, random.Random(0)),
}


def is_sorted(a: list) -> bool:
    """Инвариант 1: неубывающий порядок элементов."""
    return all(a[i] <= a[i + 1] for i in range(len(a) - 1))


class SelfCheckError(Exception):
    """Нарушен контракт или инвариант реализации."""


def expect(condition: bool, message: str) -> None:
    """Явная проверка вместо assert: assert-ы исчезают при запуске python -O."""
    if not condition:
        raise SelfCheckError(message)


def check_algorithm(fn) -> None:
    """Граничные случаи, инварианты сортировки и сверка с эталоном sorted()."""
    boundary = [
        [],                    # пустой массив
        [7],                   # один элемент
        [5, 5, 5, 5],          # все элементы равны
        [1, 2, 3, 4, 5],       # уже отсортирован
        [5, 4, 3, 2, 1],       # обратный порядок
    ]
    for a in boundary:
        res = fn(list(a))
        expect(isinstance(res, list), f"на {a} возвращён {type(res).__name__}, а не список")
        expect(is_sorted(res), f"нарушен порядок на {a}: получено {res}")
        expect(sorted(res) == sorted(a), f"не перестановка входа {a}: получено {res}")

    # Сверка с эталоном из стандартной библиотеки на сотнях случайных входов.
    rng = random.Random(0)
    for _ in range(300):
        a = [rng.randint(-100, 100) for _ in range(rng.randint(0, 80))]
        res = fn(list(a))
        expect(res == sorted(a), f"расходится с sorted() на {a}: получено {res}")


def check_counters() -> None:
    """Счётчики согласуются с теорией на известных входах."""
    # Сортировка выбором: ровно n*(n-1)/2 сравнений на любом входе.
    _, comparisons, _ = selection_sort([3, 1, 2, 5, 4])
    expect(comparisons == 10,
           f"selection_sort: неверный счётчик сравнений — {comparisons}, ожидалось 10")

    # Пузырёк на упорядоченном входе: n-1 сравнений, 0 обменов (досрочный выход).
    _, comparisons, swaps = bubble_sort([1, 2, 3, 4, 5])
    expect(comparisons == 4,
           f"bubble_sort: на упорядоченном входе сравнений {comparisons}, ожидалось 4")
    expect(swaps == 0,
           f"bubble_sort: на упорядоченном входе обменов {swaps}, ожидалось 0")

    # Вставки на упорядоченном входе: n-1 сравнений, 0 перемещений (лучший случай O(n)).
    _, comparisons, moves = insertion_sort([1, 2, 3, 4, 5])
    expect(comparisons == 4,
           f"insertion_sort: лучший случай — сравнений {comparisons}, ожидалось 4")
    expect(moves == 0,
           f"insertion_sort: лучший случай — перемещений {moves}, ожидалось 0")

    # Вставки на обратном входе: худший случай n*(n-1)/2 и сравнений, и сдвигов.
    _, comparisons, moves = insertion_sort([5, 4, 3, 2, 1])
    expect(comparisons == 10,
           f"insertion_sort: худший случай — сравнений {comparisons}, ожидалось 10")
    expect(moves == 10,
           f"insertion_sort: худший случай — перемещений {moves}, ожидалось 10")


def self_check() -> None:
    """Все проверки по разделам; при любой ошибке замеры не выполняются."""
    # fn=fn фиксирует функцию текущего шага цикла (иначе все лямбды увидят последнюю)
    checks = [(name, lambda fn=fn: check_algorithm(fn)) for name, fn in ALGORITHMS.items()]
    checks.append(("счётчики", check_counters))
    failed = 0
    print("self_check:")
    for name, check in checks:
        try:
            check()
        except NotImplementedError as err:
            where = traceback.extract_tb(err.__traceback__)[-1].name
            print(f"  {name}: не реализовано — {where} (TODO)")
            failed += 1
        except SelfCheckError as err:
            print(f"  {name}: ОШИБКА — {err}")
            failed += 1
        except Exception:  # noqa: BLE001 — падение реализации тоже результат проверки
            print(f"  {name}: ИСКЛЮЧЕНИЕ")
            traceback.print_exc(file=sys.stdout)
            failed += 1
        else:
            print(f"  {name}: OK")
    # TODO: добавить собственные проверки (стабильность, счётчики пузырька и вставок)
    #       и описать их в отчёте.
    if failed:
        raise SystemExit(f"self_check: не пройдено разделов — {failed}; "
                         f"замеры выполняются только после всех проверок.")
    print("self_check: OK")


# ---------------------------------------------------------------------------
# 6. Бенчмарк (методика — docs/reproducibility.md)
# ---------------------------------------------------------------------------

SIZES_QUADRATIC = [500, 1_000, 2_000, 4_000, 8_000]     # для простых сортировок
SIZES_QUICK = [1_000, 3_000, 10_000, 30_000, 100_000]   # для QuickSort
REPEATS = 5


def bench(fn, data: list) -> float:
    """Медиана времени выполнения fn(копия data) по REPEATS запускам, с прогревом."""
    fn(list(data))  # прогрев — не учитывается
    times = []
    for _ in range(REPEATS):
        arg = list(data)  # свежая копия: сортировка не должна получать свой результат
        t0 = time.perf_counter()
        fn(arg)
        times.append(time.perf_counter() - t0)
    return statistics.median(times)


def run_benchmarks(seed: int) -> None:
    """Замеры всех алгоритмов на трёх классах входов; результат — таблица в stdout."""
    plans = [
        ("bubble_sort", ALGORITHMS["bubble_sort"], SIZES_QUADRATIC),
        ("insertion_sort", ALGORITHMS["insertion_sort"], SIZES_QUADRATIC),
        ("selection_sort", ALGORITHMS["selection_sort"], SIZES_QUADRATIC),
        ("quick_sort", lambda a: quick_sort(a, random.Random(seed)), SIZES_QUICK),
    ]
    for name, fn, sizes in plans:
        print(f"\n{name}:")
        for n in sizes:
            for cls, data in make_inputs(n, seed).items():
                print(f"  n={n:>7}  вход={cls:<13} t={bench(fn, data):.6f} c")
    # TODO: построить log-log графики (matplotlib) по классам входов;
    # TODO: сопоставить наклоны с O(n^2) и O(n log n), объяснить расхождения
    #       (в т. ч. лучший случай вставок и поведение пузырька на упорядоченном входе);
    # TODO: включить в отчёт таблицы счётчиков сравнений/обменов.


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--variant", type=int, required=True, help="номер варианта")
    args = ap.parse_args()
    seed = 30 + args.variant
    random.seed(seed)
    self_check()
    stability_demo()
    run_benchmarks(seed)


if __name__ == "__main__":
    main()

    while len_arr != 0:
        max_index = 0
        for i in range(1, len_arr):
            b += 1
            if key(a[i - 1]) > key(a[i]):
                a[i - 1], a[i] = a[i], a[i - 1]
                max_index = i
                c += 1
        len_arr = max_index
    return a, b, c


def insertion_sort(a: list, key=None) -> tuple[list, int, int]:
    """Сортировка вставками"""
    if key is None:
        key = lambda x: x
    b = 0
    c = 0
    for i in range(1, len(a)):
        j = i
        while j > 0:
            b += 1
            if key(a[j - 1]) > key(a[j]):
                a[j - 1], a[j] = a[j], a[j - 1]
                c += 1
                j -= 1
            else:
                break
    return a, b, c


def selection_sort(a: list, key=None) -> tuple[list, int, int]:
    """Сортировка выбором"""
    if key is None:
        key = lambda x: x
    b = 0
    c = 0
    for i in range(len(a)):
        min_index = i
        for j in range(i + 1, len(a)):
            b += 1
            if key(a[min_index]) > key(a[j]):
                min_index = j
        if min_index != i:
            a[i], a[min_index] = a[min_index], a[i]
            c += 1
    return a, b, c

# ---------------------------------------------------------------------------
# 2. QuickSort с рандомизированным опорным элементом
# ---------------------------------------------------------------------------


def quick_sort(a: list, rng: random.Random | None = None, key=None) -> list:
    """QuickSort с выбором опорного через rng.randrange. Возвращает новый список"""
    if rng is None:
        rng = random.Random()
    if key is None:
        key = lambda x: x
    # Создаём копию, чтобы не изменять исходный список
    res = a.copy()
    def _partition(lo: int, hi: int) -> int:
        pivot_idx = rng.randrange(lo, hi)
        pivot = key(res[pivot_idx])
        res[pivot_idx], res[hi - 1] = res[hi - 1], res[pivot_idx]
        # Разбиение Ломуто
        store_idx = lo
        for i in range(lo, hi - 1):
            if key(res[i]) < pivot:
                res[store_idx], res[i] = res[i], res[store_idx]
                store_idx += 1
        res[store_idx], res[hi - 1] = res[hi - 1], res[store_idx]
        return store_idx

    def _quicksort(lo: int, hi: int) -> None:
        # Полуинтервал [lo, hi)
        if hi - lo > 1:
            p = _partition(lo, hi)
            _quicksort(lo, p)
            _quicksort(p + 1, hi)

    _quicksort(0, len(res))
    return res
# 3. Демонстрация стабильности на парах
def stability_demo() -> None:
    """Показать, какие из четырёх сортировок стабильны"""
    pairs = [(2, "a"), (1, "b"), (2, "c"), (1, "d"), (3, "e"), (2, "f")]
    key_first = lambda p: p[0]
    expected = "bdacfe"  # стабильный порядок меток
    def labels_of(sorted_pairs: list) -> str:
        return "".join(p[1] for p in sorted_pairs)

    print("stability_demo (порядок меток при равных ключах):")
    print(f" исходный порядок меток: {labels_of(pairs)};")
    print(f" стабильный порядок был бы: {labels_of(sorted(pairs, key=key_first))}")

    stable_flag = []
    for name, fn in (
        ("bubble_sort", bubble_sort),
        ("insertion_sort", insertion_sort),
        ("selection_sort", selection_sort),
    ):
        res = fn(list(pairs), key=key_first)[0]
        stable = labels_of(res) == expected
        stable_flag.append((name, stable))
        print(f"  {name:<14} -> {labels_of(res)}  {'стабильна' if stable else 'НЕ стабильна'}")

    res = quick_sort(pairs, random.Random(0), key=key_first)
    stable = labels_of(res) == expected
    stable_flag.append(("quick_sort", stable))
    print(f"  {'quick_sort':<14} -> {labels_of(res)}  {'стабильна' if stable else 'НЕ стабильна'}")
    print("  вывод: пузырёк и вставки стабильны; выбор и QuickSort — нет")
# 4. Классы входов
def make_inputs(n: int, seed: int) -> dict[str, list[int]]:
    """Три класса входов размера n: упорядоченный, случайный, обратный."""
    rng = random.Random(seed + n)  # свой поток для каждого размера
    data = [rng.randint(-1_000_000, 1_000_000) for _ in range(n)]
    return {
        "упорядоченный": sorted(data),
        "случайный": data,
        "обратный": sorted(data, reverse=True),
    }

ALGORITHMS = {
    "bubble_sort": lambda a: bubble_sort(a)[0],
    "insertion_sort": lambda a: insertion_sort(a)[0],
    "selection_sort": lambda a: selection_sort(a)[0],
    "quick_sort": lambda a: quick_sort(a, random.Random(0)),
}


def is_sorted(a: list) -> bool:
    """Инвариант 1: неубывающий порядок элементов"""
    return all(a[i] <= a[i + 1] for i in range(len(a) - 1))


class SelfCheckError(Exception):
    """Нарушен контракт или инвариант реализации"""


def expect(condition: bool, message: str) -> None:
    """Явная проверка вместо assert"""
    if not condition:
        raise SelfCheckError(message)


def check_algorithm(fn) -> None:
    """Граничные случаи, инварианты сортировки и сверка с эталоном sorted"""
    boundary = [
        [],                    # пустой массив
        [7],                   # один элемент
        [5, 5, 5, 5],          # все элементы равны
        [1, 2, 3, 4, 5],       # уже отсортирован
        [5, 4, 3, 2, 1],       # обратный порядок
    ]
    for a in boundary:
        res = fn(list(a))
        expect(isinstance(res, list), f"на {a} возвращён {type(res).__name__}, а не список")
        expect(is_sorted(res), f"нарушен порядок на {a}: получено {res}")
        expect(sorted(res) == sorted(a), f"не перестановка входа {a}: получено {res}")
    # Сверка с эталоном из стандартной библиотеки на сотнях случайных входов.
    rng = random.Random(0)
    for _ in range(300):
        a = [rng.randint(-100, 100) for _ in range(rng.randint(0, 80))]
        res = fn(list(a))
        expect(res == sorted(a), f"расходится с sorted() на {a}: получено {res}")


def check_counters() -> None:
    """Счётчики согласуются с теорией на известных входах"""
    # Сортировка выбором: ровно n*(n-1)/2 сравнений на любом входе
    _, comparisons, _ = selection_sort([3, 1, 2, 5, 4])
    expect(comparisons == 10,
           f"selection_sort: неверный счётчик сравнений — {comparisons}, ожидалось 10")

    # Пузырёк на упорядоченном входе: n-1 сравнений, 0 обменов
    _, comparisons, swaps = bubble_sort([1, 2, 3, 4, 5])
    expect(comparisons == 4,
           f"bubble_sort: на упорядоченном входе сравнений {comparisons}, ожидалось 4")
    expect(swaps == 0,
           f"bubble_sort: на упорядоченном входе обменов {swaps}, ожидалось 0")

    # Вставки на упорядоченном входе: n-1 сравнений, 0 перемещений
    _, comparisons, moves = insertion_sort([1, 2, 3, 4, 5])
    expect(comparisons == 4,
           f"insertion_sort: лучший случай — сравнений {comparisons}, ожидалось 4")
    expect(moves == 0,
           f"insertion_sort: лучший случай — перемещений {moves}, ожидалось 0")

    # Вставки на обратном входе: худший случай n*(n-1)/2 и сравнений, и сдвигов
    _, comparisons, moves = insertion_sort([5, 4, 3, 2, 1])
    expect(comparisons == 10,
           f"insertion_sort: худший случай — сравнений {comparisons}, ожидалось 10")
    expect(moves == 10,
           f"insertion_sort: худший случай — перемещений {moves}, ожидалось 10")


def self_check() -> None:
    """Все проверки по разделам"""
    checks = [(name, lambda fn=fn: check_algorithm(fn)) for name, fn in ALGORITHMS.items()]
    checks.append(("счётчики", check_counters))
    failed = 0
    print("self_check:")
    for name, check in checks:
        try:
            check()
        except NotImplementedError as err:
            where = traceback.extract_tb(err.__traceback__)[-1].name
            print(f"  {name}: не реализовано — {where} (TODO)")
            failed += 1
        except SelfCheckError as err:
            print(f"  {name}: ОШИБКА — {err}")
            failed += 1
        except Exception:
            print(f"  {name}: ИСКЛЮЧЕНИЕ")
            traceback.print_exc(file=sys.stdout)
            failed += 1
        else:
            print(f"  {name}: OK")
    if failed:
        raise SystemExit(f"self_check: не пройдено разделов — {failed}; "
                         f"замеры выполняются только после всех проверок.")
    print("self_check: OK")
# 6. Бенчмарк
SIZES_QUADRATIC = [500, 1_000, 2_000, 4_000, 8_000]     # для простых сортировок
SIZES_QUICK = [1_000, 3_000, 10_000, 30_000, 100_000]   # для QuickSort
REPEATS = 5


def bench(fn, data: list) -> float:
    """Медиана времени выполнения fn(копия data) по REPEATS запускам, с прогревом"""
    fn(list(data))  # прогрев — не учитывается
    times = []
    for _ in range(REPEATS):
        arg = list(data)  # свежая копия
        t0 = time.perf_counter()
        fn(arg)
        times.append(time.perf_counter() - t0)
    return statistics.median(times)


def run_benchmarks(seed: int) -> None:
    """Замеры всех алгоритмов на трёх классах входов"""
    plans = [
        ("bubble_sort", ALGORITHMS["bubble_sort"], SIZES_QUADRATIC),
        ("insertion_sort", ALGORITHMS["insertion_sort"], SIZES_QUADRATIC),
        ("selection_sort", ALGORITHMS["selection_sort"], SIZES_QUADRATIC),
        ("quick_sort", lambda a: quick_sort(a, random.Random(seed)), SIZES_QUICK),
    ]
    for name, fn, sizes in plans:
        print(f"\n{name}:")
        for n in sizes:
            for cls, data in make_inputs(n, seed).items():
                print(f"  n={n:>7}  вход={cls:<13} t={bench(fn, data):.6f} c")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--variant", type=int, required=True, help="номер варианта")
    args = ap.parse_args()
    seed = 30 + args.variant
    random.seed(seed)
    self_check()
    stability_demo()
    run_benchmarks(seed)


if __name__ == "__main__":
    main()

def hanoi(n: int, src: str = "A", dst: str = "C", aux: str = "B",
          moves: list[tuple[str, str]] | None = None) -> int:
    """Ханойские башни: перенести n дисков со стержня src на dst, вернуть число перемещений.

    Если передан список moves, каждое перемещение верхнего диска дописывается
    в него парой (откуда, куда). self_check проигрывает эти ходы и проверяет,
    что больший диск ни разу не кладётся на меньший, все диски оказываются
    на dst, а число перемещений равно 2**n - 1.
    """
    if moves is None:
        moves = []
    if n == 0:
        return 0
    count1 = hanoi(n - 1, src, aux, dst, moves)
    moves.append((src, dst))
    count2 = hanoi(n - 1, aux, dst, src, moves)
    return count1 + 1 + count2


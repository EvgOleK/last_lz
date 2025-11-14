def frustumVolume(S1: float, S2: float, h: float) -> float:
    return (h / 3) * (S1 + S2 + (S1 * S2) ** 0.5)


def runPyramid() -> None:
    print("=== Вычисление объема усеченной пирамиды ===")
    S1 = float(input("Введите площадь нижнего основания: "))
    S2 = float(input("Введите площадь верхнего основания: "))
    h = float(input("Введите высоту: "))

    volume = frustumVolume(S1, S2, h)
    print(f"Объем усеченной пирамиды: {volume}")
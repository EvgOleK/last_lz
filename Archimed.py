def runArchimed() -> None:
    print("=== Проверка плавучести объекта ===")
    weight = float(input("Введите массу объекта (кг): "))
    volume = float(input("Введите объем погруженной части объекта (м^3): "))
    densityObject = float(input("Введите плотность объекта (кг/м^3): "))

    densityWater = 1.0 

    isFloating = lambda densityObject, densityWater: densityObject < densityWater

    if isFloating(densityObject, densityWater):
        print("Объект будет плавать в воде.")
    else:
        print("Объект утонет.")

import pyramid
import Archimed

def main() -> None:
    print("=== Главное меню ===")
    print("1 - Вычислить объем усеченной пирамиды")
    print("2 - Проверить плавучесть объекта")

    choice = input("Выберите задачу (1 или 2): ")

    if choice == "1":
        pyramid.runPyramid()
    elif choice == "2":
        Archimed.runArchimed()
    else:
        print("Некорректный выбор!")
        return 0;

if __name__ == "__main__":
    main()
"""главный цикл программы"""

import operations
import ui


def main():
    """главный цикл"""
    oprations.SANDBOX_DIR.mkdir(parents=True, exist_ok=True)
    current = operations.SANDBOX_DIR

    while True:
        try:
            items = operations.list_directory(current)
        except OSError as error:
            ui.show_error(f"не удалось проситать папку: {error}")
            continue

        try:
            if choice == 1:
                item = ui.ask_number(items, "Номер папки: ")
                if item is None:
                    continue
                if not item.is_dir():
                    ui.show_error("это файл, а не папка")
                    continue
                if not operations.is_inside(item, operations.SANDBOX_DIR):
                    ui.show_error("выход за пределы рабочей папки запрещен")
                    continue
                current = item

            elif choice == 2:
                if current == operations.SANDBOX_DIR:
                    continue
                current = current.parent

            elif choice == 3:
                name = ui.ask_name("Имя новой папки: ")
                if name is None:
                    continue
                if (current / name).exists():
                    ui.show_error("объект с таким именем уже существует")
                    continue
                operations.create_folder(current, name)
                ui.show_message(f"папка «{name}» создана")

            elif choice in {4, 5, 6}:
                ui.show_error("операция пока не реализована")

            elif choice == 7:
                break

        except OSError as error:
            ui.show_error(str(error))

    print("До освидания")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nРабота прервана пользователем")
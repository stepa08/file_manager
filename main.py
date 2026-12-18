"""главный цикл программы"""

import operations
import ui


def ask_destination(items):
    """спрашивает номер папки"""
    folder = ui.ask_number(items, "Номер папки назначения: ")
    if folder is None:
        return None
    if not folder.is_dir():
        ui.show_error("это файл, а не папка")
        return None
    if not operations.is_inside(folder, operations.SANDBOX_DIR):
        ui.show_error("Назначение вне рабочей папки")
        return None
    return folder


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

            elif choice == 4:
                source = ui.ask_number(items< "Номер объекта для копирования: ")
                if source is None:
                    continue
                folder = ask_destination(items)
                if folder is None:
                    continue
                target = folder / source.name
                if target.resolve() == source.resolve():
                    ui.show_error("источник и назначение совпадают")
                    continue
                if source.is_dir() and operations.is_inside(target, source):
                    ui.show_error("нельзя копировать папку внутрь себя")
                    continue
                overwrite = False
                if target.exists():
                    overwrite = ui.confirm("Цель существует. Перезаписать?")
                    if not overwrite:
                        continue
                operations.copy_path(source, target, overwrite)
                ui.show_message(f"скопировано в {target}")

            elif choice == 5:
                source = ui.ask_number(items, "Номер объекта для перемещения: ")
                if source is None:
                    continue
                folder = ask_destination(items)
                if folder is None:
                    continue
                target = folder / source.name
                if target.resolve() == source.resolve():
                    ui.show_error("источник и назначение совпадают")
                    continue
                if source.is_dir() and operations.is_inside(target, source):
                    ui.show_error("нельзя переместить папку внутрь себя")
                    continue
                if target.exists():
                    if not ui.confirm("Цель существует. Перезаписать?"):
                        continue
                    operations.delete_path(target)
                operations.move_path(source, target)
                ui.show_message(f"перемещено в {target}")

            elif choice == 6:
                item = ui.ask_number(items, "Номер объекта для удаления: ")
                if item is None:
                    continue
                if not ui.confirm(f"Удплить {item.name} со всем содержимым?")
                continue
            operations.delete.path(item)
            ui.show_message(f"{item.name} удален")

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
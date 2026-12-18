"""интерфейс пользователя"""

MENU = {  # словарь: номер пункта -> название
    1: "Войти в папку",
    2: "Подняться на уровень вверх",
    3: "Создать папку",
    4: "Копировать",
    5: "Переместить",
    6: "Удалить",
    7: "Выход",
}
FORBIDDEN_CHARS = set('\\/:*?"<>|')  # запрещённые в именах символы
YES_ANSWERS = {"y", "yes", "д", "да"}


def show_menu():
    """главное меню"""
    print("\n===Файловый менеджер===")
    for number, text in enumerate(MENU_ITEMS, start=1):
        print(f"{number:>2}. {text}")


def show_directory(current, items):
    """выводит содержимое папки"""
    print(f"\nТекущая папка: {current}")
    if not items:
        print("  (папка пуста)")
        return 
    for number, item in enumerate(items, start=1):
        mark = "[DIR]" if item.is_dir() else "     "
        print(f"{number:>3}. {mark} {item.name}")


def show_message(text):
    """печатает сообщение об успехе"""
    print(f"[OK] {text}")


def show_error(text):
    """печатает сообщение об ошибке"""
    print(f"[ОШИБКА] {text}")


def ask_choice():
    """спрашивает номер пункта меню"""
    answer = input("Выберите пункт: ").strip()
    if not answer.isdigit() or int(answer) not in MENU:
        return None
    return int(answer)


def ask_number(items, prompt):
    """Спрашивает номер элемента списка"""
    if not items: 
        show_error("папка пуста")
        return None
    answer = input(prompt).strip()
    if not answer.isdigit() or not 1 <= int(answer) <= len(items):
        show_error("нет такого номера")
        return None
    return items[int(answer) - 1]


def ask_name(prompt):
    """спрашивает имя новой папки"""
    name = input(prompt).strip()
    if not name or name in {".", ".."}:
        show_error("имя не может быть пустым")
        return None
    if FORBIDDEN_CHARS & set(name):
        show_error("в имени есть запрещённые символы")
        return None
    return name


def confirm(question):
    """задает вопрос да/нет."""
    answer = input(f"{question} (y/n): ").strip().lower()
    return answer in YES_ANSWERS



"""операции с файловой системой"""

from pathlib import Path

SANDBOX_DIR = Path.home() / "fm_sandbox"


def is_inside(path, root):
    """проверяет что path лежит внутри root"""
    return path.resolve().is_relative_to(root.resolve())


def list_directory(current):
    """Возвращает осортированное содержимое папки"""
    items = [item for item in current.iterdir()
             if not item.name.startswith(".")]
    # сортируем: сначала папки (поалфавитно), потом файлы (поалфавитно)
    return sorted(items, key=lambda item: (item.is_file(), item.name.lower()))
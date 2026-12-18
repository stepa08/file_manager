"""операции с файловой системой"""

from pathlib import Path

SANDBOX_DIR = Path.home() / "fm_sandbox"
CHUNK_SIZE = 64 * 1024 # размер блока при копировании, 64 КБ


def is_inside(path, root):
    """проверяет что path лежит внутри root"""
    return path.resolve().is_relative_to(root.resolve())


def list_directory(current):
    """Возвращает осортированное содержимое папки"""
    items = [item for item in current.iterdir()
             if not item.name.startswith(".")]
    # сортируем: сначала папки (поалфавитно), потом файлы (поалфавитно)
    return sorted(items, key=lambda item: (item.is_file(), item.name.lower()))


def create_folder(parent, name):
    """Создаёт папку name внутри parent, возвращает путь к ней
    """
    target = parent / name
    target.mkdir()
    return target


def copy_file(source, target):
    """копирует содержимое фала блоками по CHUNK_SIZE байт"""
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            chunk = src.read(CHUNK_SIZE)
            if not chunk:
                break
            dst.write(chunk)


def copy_path(source, target, overwrite=False):
    """копирует файл или папку в target, существующие файлы пропускаются"""
    if source.is_dir():
        target.mkdir(exist_ok=True)
        for child in source.iterdir():
            copy_path(child, target /child.name, overwrite)
    elif overwrite or not target.exists():
        copy_file(source, target)


def delete_path(path):
    """удаляет файл или папку со всем содержимым"""
    if path.is_symlink():
        path.unlink()
    elif path.is_dir():
        for child in path.iterdir():
            delete_path(child)
        path.rmdir()
    else:
        path.unlink()


def move_path(source, target):
    """перемещает файл или папку в target"""
    source.rename(target)
    
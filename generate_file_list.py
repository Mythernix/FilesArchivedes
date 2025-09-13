import os
import sys
from pathlib import Path

def generate_file_list(directory_path, output_file="file_list.txt"):
    """
    Генерирует список файлов в указанном формате
    
    Args:
        directory_path (str): Путь к директории для сканирования
        output_file (str): Имя выходного файла
    """
    
    # Проверяем существование директории
    if not os.path.exists(directory_path):
        print(f"Ошибка: Директория '{directory_path}' не существует!")
        return
    
    if not os.path.isdir(directory_path):
        print(f"Ошибка: '{directory_path}' не является директорией!")
        return
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            # Рекурсивно обходим все файлы в директории
            for root, dirs, files in os.walk(directory_path):
                for file in files:
                    # Получаем полный путь к файлу
                    full_path = os.path.join(root, file)
                    
                    # Получаем относительный путь (без начальной директории)
                    rel_path = os.path.relpath(full_path, directory_path)
                    
                    # Заменяем обратные слеши на прямые (для Windows)
                    rel_path = rel_path.replace('\\', '/')
                    
                    # Генерируем ссылку для скачивания
                    download_url = f"https://github.com/Mythernix/FilesArchive/releases/download/Modses/{file}"
                    
                    # Записываем в файл в нужном формате
                    f.write(f"1.0|{rel_path}|{download_url}\n")
        
        print(f"Список файлов успешно создан: {output_file}")
        print(f"Обработано файлов: {sum([len(files) for r, d, files in os.walk(directory_path)])}")
        
    except Exception as e:
        print(f"Произошла ошибка: {e}")

def main():
    """Основная функция"""
    
    if len(sys.argv) > 1:
        directory = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else "file_list.txt"
    else:
        # Если аргументы не переданы, используем текущую директорию
        directory = input("Введите путь к директории (по умолчанию - текущая): ").strip()
        if not directory:
            directory = "."
        
        output_file = input("Введите имя выходного файла (по умолчанию file_list.txt): ").strip()
        if not output_file:
            output_file = "file_list.txt"
    
    generate_file_list(directory, output_file)

if __name__ == "__main__":
    main()
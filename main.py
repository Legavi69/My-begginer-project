import os
import subprocess

def clean_pc():

    print("Начинаем очистку ПК...")

    print("Удаление временных файлов...")
    try:
        temp_dir = os.environ.get("TEMP") 
        if temp_dir:
            for filename in os.listdir(temp_dir):
                file_path = os.path.join(temp_dir, filename)
                try:
                    if os.path.isfile(file_path) or os.path.islink(file_path):
                        os.unlink(file_path)
                    elif os.path.isdir(file_path):
                        os.rmdir(file_path)    
                except Exception as e:
                    print(f"Не удалось удалить {file_path}. Ошибка: {e}")
        else:
            print("Переменная окружения TEMP не найдена.")
    except Exception as e:
        print(f"Ошибка удаления временных файлов: {e}")


 
    print("Запуск очистки диска...")
    try:
        subprocess.run(["cleanmgr.exe", "/sagerun:1"], check=True)  
        print("Очистка диска завершена.")
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при запуске cleanmgr.exe: {e}")

    
    print("Очистка prefetch...")
    try:
        prefetch_dir = os.path.join(os.environ['SystemRoot'], 'Prefetch')
        for filename in os.listdir(prefetch_dir):
                file_path = os.path.join(prefetch_dir, filename)
                try:
                    if os.path.isfile(file_path) or os.path.islink(file_path):
                        os.unlink(file_path)  
                    elif os.path.isdir(file_path):
                        os.rmdir(file_path)    
                except Exception as e:
                    print(f"Не удалось удалить {file_path}. Ошибка: {e}")

    except Exception as e:
        print(f"Ошибка при очистке Prefetch: {e}")


    print("Очистка ПК завершена.")

if __name__ == "__main__":
    clean_pc()

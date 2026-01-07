import datetime, sys
from pathlib import Path

def myfunc(file_path):
    full_path = Path(file_path)
    
    my_log_path = "/var/log/custom/app.log"
    dir_create = Path("/var/log/custom/").exists()
    print(f"Directory exists: {dir_create}")
    if not dir_create:
        Path("/var/log/custom/").mkdir(parents=True, exist_ok=True)
    my_file_path = Path(my_log_path).exists()
    print(f"Log file exists: {my_file_path}")
    if not my_file_path:
        Path(my_log_path).touch()

    with open(my_log_path, 'a') as f:
        f.write(f"File Path: {full_path}\n")
        
        print(f"Checking existence of: {full_path.exists()}")
        if not full_path.exists():
            f.write("The specified file does not exist.\n")
            return "File does not exist."
        
        file_objs = full_path.stat()
        f.write(f"File Size: {file_objs.st_size} bytes \n")
        mod_time = datetime.datetime.fromtimestamp(file_objs.st_mtime)
        f.write(f"Last Modified Time: {mod_time} \n")
    
    return "Hello, World!"


if __name__ == "__main__":
    if not len(sys.argv) <= 2:
        sys.exit(1)
    file_path = sys.argv[1]
    myfunc(file_path)
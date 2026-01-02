import os, shutil
def read(path):
    with open(path, 'r') as f: return f.read()
def write(path, data):
    with open(path, 'w') as f: f.write(data)
def exists(path):
    return os.path.exists(path)
def mkdir(path):
    os.makedirs(path, exist_ok=True)

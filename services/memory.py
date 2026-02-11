from utils.get_path import resource_path
def add_memory(text):
    with open(resource_path('Makima/memory/memory.txt'), "a", encoding="utf-8") as f:
        f.write(text.strip() + "\n")

def load_memory():
    try:
        with open(resource_path('Makima/memory/memory.txt'), "r", encoding="utf-8") as f:
            return f.read()
    except:
        return ""
from collections import deque
import json
import os

MEMORY_FILE = "assistant_memory.json"
CONTEXT_LIMIT = 5

if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, 'r') as f:
        try:
            memory = json.load(f)
        except:
            memory = {}
else:
    memory = {}

if 'conversation' not in memory or not isinstance(memory['conversation'], list):
    memory['conversation'] = []

memory['conversation'] = deque(memory['conversation'], maxlen=CONTEXT_LIMIT)

def save_memory():
    memory_to_save = memory.copy()
    memory_to_save['conversation'] = list(memory_to_save['conversation'])
    with open(MEMORY_FILE, 'w') as f:
        json.dump(memory_to_save, f)

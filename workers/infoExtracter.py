from multiprocessing import  Queue

from brain.hippocampus import selectInfo
from services.memory import add_memory

def infoExtration(task_queue: Queue):
     while True:
        item = task_queue.get()   # ONLY ONE GET
        print(f"task_queue: {item}")

        task, payload = item
        if task == "infoExtract" and payload:
            print(f"Extracted fact: {task, payload, item}")
            facts = selectInfo(payload)
            print(f"Extracted fact: {facts}")
            if len(facts) > 0:
                for fact in facts:
                    print(f"Extracted fact: {fact}")
                    add_memory(fact)
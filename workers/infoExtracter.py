from multiprocessing import  Queue

from brain.hippocampus import selectInfo

def infoExtration(task_queue: Queue):
     while True:
        task, payload = task_queue.get()

        if task == "infoExtract" and payload:
            text = payload

            facts = selectInfo(text)
            print(facts)
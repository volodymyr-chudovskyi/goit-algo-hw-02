from queue import Queue
import time
import random

# Створюємо чергу заявок
request_queue = Queue()

# Лічильник для унікальних заявок
request_id = 1

def generate_request():
    """
    Створює нову заявку та додає її до черги.
    """
    global request_id
    request = f"Request #{request_id}"
    request_queue.put(request)
    print(f"Створено: {request}")
    request_id += 1

def process_request():
    """
    Обробляє заявку з черги.
    """
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Оброблено: {request}")
    else:
        print("Черга порожня — немає що обробляти.")

while True:
    if random.random() < 0.7:
        generate_request()

    process_request()
    time.sleep(1)
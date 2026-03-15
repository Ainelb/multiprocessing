import time
import random
import threading

def create_file(i):
    time.sleep(1)
    number = random.randint(1, 1000)

    with open(f'file_{i}.txt', 'w') as f:
        f.write(str(number))

start = time.time()
for i in range(1000):
    create_file(i)

end = time.time()
print('Обычное выполнение:', end - start)

threads = []
start = time.time()

for i in range(1000):
    t = threading.Thread(target=create_file, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end = time.time()
print('Многопоточное выполнение:', end - start)

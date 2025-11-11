import threading
import time

def new():
    for i in range(6):
        print('Single Thread')
        time.sleep(1)

def multi(num):
    for n in num:
        time.sleep(2)
        print(n * n)
    
lista = [1,3,4,6,7] 

test = threading.Thread(target=new)
testTwo = threading.Thread(target=multi , args=(lista,))

test.start()
testTwo.start()
test.join()
testTwo.join()
print('Deu bom')

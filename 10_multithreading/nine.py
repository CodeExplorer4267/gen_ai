#Create a shared container where one process will put some value and other process will take it 
from multiprocessing import Process,Queue

def producer(q):
    q.put("Hello from process 1!!")
    q.put([20,30,40])

def consumer(q):
    while not q.empty():
        print(q.get())

# if __name__=="__main__":
#     queue=Queue()
#     p1=Process(target=producer,args=(queue,))
#     p2=Process(target=consumer,args=(queue,))
#     p1.start()
#     p1.join()
#     p2.start()
#     p2.join()

# Value=Sharing a single variable . Create three processes which will share a variable and increament and decreament it's value 

from multiprocessing import Value,Process

def increament(counter):
    for _ in range(10000):
        with counter.get_lock():
            counter.value+=1

def decreament(counter):
    for _ in range(5000):
        with counter.get_lock():
            counter.value-=1

if __name__=="__main__":
    counter=Value('i',0)
    p1=Process(target=increament,args=(counter,))
    p2=Process(target=decreament,args=(counter,))
    p3=Process(target=increament,args=(counter,))
    p1.start()
    p2.start()
    p3.start()
    p1.join()
    p2.join()
    p3.join()
    print(f"Final Counter value: {counter.value}") #5000


        
        
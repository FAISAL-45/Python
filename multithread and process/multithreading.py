import threading
import time
def print_numbers():
    for i in range(5):
        time.sleep(2)
        print(f"the number is:{i}")
def print_letters():
    for letter in "abcde":
        time.sleep(2)
        print(f"the letter is:{letter}")

# CREATE TWO THREADS
t1=threading.Thread(target=print_numbers)
t2=threading.Thread(target=print_letters)

a=time.time() 

# START THE THREAD
t1.start()
t2.start()

# WAIT FOR THE COMPLETION OF THE THREAD

t1.join()
t2.join()


b=time.time()-a
print(b) 

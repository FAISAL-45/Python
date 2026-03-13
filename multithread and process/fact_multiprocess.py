import multiprocessing
import time
import sys
import math

sys.set_int_max_str_digits(100000)

def compute_factorial(number):
        print(f"computing factorial of {number}")
        result=math.factorial(number)
        print(f"factorial of {number} is {result}")

if __name__=="__main__":
        numbers=[500,600,700]
        start_time=time.time()

        with multiprocessing.Pool() as pool:
                results=pool.map(compute_factorial,numbers)

        end_time=time.time()
        print(f"results: {results}")
        print(f"time taken: {end_time-start_time} seconds")
        

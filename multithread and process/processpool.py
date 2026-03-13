from concurrent.futures import ProcessPoolExecutor
import time

def square_numbers(number):
    time.sleep(2)
    return f"square:{number*number}"

number=[1,2,3,4,5,6,7,8,8,8,17,64,23]
if __name__=="__main__":
        with ProcessPoolExecutor(max_workers=3) as executor:
          results=executor.map(square_numbers,number)

        for result in results:
          print(result)
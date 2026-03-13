import multiprocessing
import time

# Function to print square numbers
def square_numbers():
    for i in range(5):
        time.sleep(2)
        print(f"Square: {i*i}")

# Function to print cube numbers
def cube_numbers():
    for i in range(5):
        time.sleep(2)
        print(f"Cube: {i*i*i}")

if __name__ == "__main__":   
    # Creating two processes
    p1 = multiprocessing.Process(target=square_numbers)
    p2 = multiprocessing.Process(target=cube_numbers)

    start_time = time.time()

    # Start both processes
    p1.start()
    p2.start()

    # Wait for both processes to complete
    p1.join()
    p2.join()

    # Calculate and print total time taken
    total_time = time.time() - start_time
    print(f"Total time taken: {total_time} seconds")

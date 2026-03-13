import logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s-%(name)s- %(levelname)s-%(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler("app1,log"),
        logging.StreamHandler()
    ]
)
logging.getLogger("arithmeticApp")

def add(a,b):
    result=a+b
    logging.debug(f"addition of {a}+{b}={result}")
    return result
def sub(a,b):
    result=a-b
    logging.debug(f"subtraction of {a}-{b}={result}")
    return result
def mul(a,b):
    result=a*b
    logging.debug(f"multiplication of {a}*{b}={result}")
    return result
def div(a,b):
    try:
        result=a/b
        logging.debug(f"division of {a}/{b}={result}")
        return result
    except ZeroDivisionError as zd:
        logging.error("cant divide by zero")
        print(zd)
        return None
add(10,20)
sub(20,10)
mul(10,10)
div(50,25)
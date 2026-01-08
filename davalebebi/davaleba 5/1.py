import random
import math

def estimate_pi(n, seed=None):
    if seed is not None:
        random.seed(seed)

    counter = 0
    for _ in range(n):
        a = random.random()  
        b = random.random()  
        if math.sqrt(a ** 2 + b ** 2) <= 1:
            counter += 1
   
    print(4 * counter / n) 

for n in [10, 1000, 100000, 10000000]:
    estimate_pi(n)

import random
import time

for i in range(random.randint(5,10)):
    print(f"Boot Program Files {i+random.randint(1,2)} of 10...", end='\r')
    time.sleep(0.5)

print("Bootup Complete                             ")
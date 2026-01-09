# The goal here will be to determine whether or not numbers of a given range are prime

def calculate_primes(lower_range, upper_range):
    
    for i in range(lower_range, upper_range + 1):
        prime_check = []
        if i != 0:
            for x in range(i + 1):
                if len(prime_check) > 2:
                    break
                if x != 0:
                    if i % x == 0:
                        prime_check.append(i)
            if len(prime_check) <= 2:
                primes.append(i)
    primes.remove(1)
    print(primes)
            
            


# Set the range upper and lower bounds that you want to check in
upper_range = 100000
lower_range = 0

# Empty list that will get printed
primes = []

calculate_primes(lower_range, upper_range)


import sympy
import random
import datetime
import time as t

def main():
    n_primes = 0
    primes = []
    not_prime = []

    while n_primes < 10000000:
        candidate = random.randint(2, 1000000000000000)

        if sympy.isprime(candidate) and candidate not in primes and candidate not in not_prime:
            primes.append(candidate)
            n_primes += 1
        else:
            not_prime.append(candidate)

    
    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    small_primes_file = 'Corpus/small_primes-' + timestamp + '.txt'
    f = open(small_primes_file, 'a+')
    primes.sort()

    for prime in primes:
        f.write(str(prime) + '\n')
    
    f.close()

if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
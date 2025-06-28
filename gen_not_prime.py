import sympy
import datetime
import time as t

def main():
    candidate = 1
    not_prime_count = 0
    target = 50000000

    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    small_primes_file = 'Corpus/non_primes-' + timestamp + '.txt'
    f = open(small_primes_file, 'a+')

    while not_prime_count < target:
        if sympy.isprime(candidate) == False:
            not_prime_count += 1
            f.write('{not_prime}\n'.format(not_prime = candidate))

            if not_prime_count % 10000 == 0:
                print('[+] Number of non-primes generated: {number}'.format(number = not_prime_count))
        
        candidate += 1




if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
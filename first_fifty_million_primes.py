import sympy
import datetime
import time as t

def main():
    primes = []
    count = 0 
    candidate = 2

    while count <= 50000000:
        if sympy.isprime(candidate):
            primes.append(candidate)
            count += 1
        
        candidate += 1

        if count % 1000 == 0 and count != 0:
            print('[+] Number of Primes Found: {count}'.format(count=count))
        
        
    
    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    small_primes_file = 'Corpus/small_primes-' + timestamp + '.txt'
    f = open(small_primes_file, 'a+')  

    for prime in primes:
        f.write(str(prime) + '\n') 


if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
import sympy
import datetime
import time as t

def main():
    target_numnber_of_pairs = 50000000
    pair_count = 0
    close_prime_pair = []
    candidate = 0

    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    close_primes_file = 'Corpus/close_primes-' + timestamp + '.txt'
    f = open(close_primes_file, 'a+')


    while pair_count < target_numnber_of_pairs:
        if sympy.isprime(candidate) == True:
            close_prime_pair.append(candidate)
        
        candidate = candidate + 1

        if len(close_prime_pair) == 2:
            f.write(str(close_prime_pair[0]) + " " + str(close_prime_pair[1]) + "\n")
            pair_count = pair_count + 1
            close_prime_pair.pop()
            close_prime_pair.pop()

            if pair_count % 10000 == 0:
                print("Number of close prime pairs generated: {pairs}".format(pairs = pair_count))
    


if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
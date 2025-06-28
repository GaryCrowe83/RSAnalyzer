import time as t
import datetime
def main():
    
    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    small_primes_file = 'Corpus/square-roots-' + timestamp + '.txt'
    f = open(small_primes_file, 'a+')

    target = 50000000

    for x in range(0, target+1):
        f.write(str(x) + " " + str(pow(x, 0.5)) + '\n')

        if x % 10000 == 0:
            print('[+] Number of Square-roots generated: {count}'.format(count = x))



if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
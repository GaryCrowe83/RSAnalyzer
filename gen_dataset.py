import datetime
import time as t
import secrets
def main():
    small_primes_file = 'Corpus/encrypted_with_small_primes-27-05-2025 17-25-44.txt'
    same_primes_file = 'Corpus/encrypted_with_same_primes-26-05-2025 13-50-34.txt'
    non_primes_file = 'Corpus/encrypted_with_non_primes-29-05-2025 14-34-10.txt'
    close_primes_file = 'Corpus/encrypted_with_close_primes-28-05-2025 09-41-14.txt'

    print('[+] Loading data...')
    small_primes = open(small_primes_file, 'r').read().splitlines()
    same_primes = open(same_primes_file, 'r').read().splitlines()
    non_primes = open(non_primes_file, 'r').read().splitlines()
    close_primes = open(close_primes_file, 'r').read().splitlines()

    print('[+] Creating dataset...')
    classifiers = [1,2,3,4]
    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    dataset_file = 'Corpus/dataset-' + timestamp + '.txt'
    f = open(dataset_file, 'a+')

    target = 10000
    count = 0
    i = 0
    selected = []

    while i < target:
        classifier = secrets.SystemRandom().choice(classifiers)
        print('[+] Classifier selected: {classify}'.format(classify = classifier))

        if classifier == 1:
            while True:
                select = secrets.SystemRandom().choice(small_primes)
                if select in selected:
                    print('[-] Case already selected: {choice}'.format(choice = select))
                    continue
                else:
                    f.write(select + '\n')
                    selected.append(selected)
                    count = count + 1
                    break
        elif classifier == 2:
            while True:
                select = secrets.SystemRandom().choice(same_primes)
                if select in selected:
                    print('[-] Case already selected: {choice}'.format(choice = select))
                    continue
                else:
                    f.write(select + '\n')
                    selected.append(selected)
                    count = count + 1
                    break          
        elif classifier == 3:
            while True:
                select = secrets.SystemRandom().choice(non_primes)
                if select in selected:
                    print('[-] Case already selected: {choice}'.format(choice = select))
                    continue
                else:
                    f.write(select + '\n')
                    selected.append(selected)
                    count = count + 1
                    break
        elif classifier == 4:
            while True:
                select = secrets.SystemRandom().choice(close_primes)
                if select in selected:
                    print("[-] Case already selected: {choice}".format(choice = select))
                else:
                    f.write(select + '\n')
                    selected.append(selected)
                    count = count + 1
                    break    
        else:
            print('[!] Error: No classifier selected!')
            break

        print('[+] Number of cases selected: {counter}'.format(counter = count))
        i = i + 1

    
if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
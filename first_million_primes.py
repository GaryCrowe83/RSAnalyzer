import datetime

def main():
    file_name = 'Corpus/small_primes-15-03-2025 22-27-49.txt'

    f = open(file_name)

    x = f.read().splitlines()
    y = []
    z = []
    count = 0

    for line in x:
        y.append(line.split(" "))

    for a in y:
        for b in a:
            z.append(b)

    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    small_primes_file = 'Corpus/small_primes-' + timestamp + '.txt'
    f = open(small_primes_file, 'a+')

    include = []

    for elem in z:
        if elem != '':
             include.append(elem)

    include = include[6:]

    for elem in include:
        f.write(elem + '\n')
    




if __name__ == '__main__':
    main()
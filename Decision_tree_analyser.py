import pickle
import math
import secrets
import time as t
from decimal import Decimal as dec

def main():
    model_file = 'models/decision_trees/decision_tree-27-04-2025 18-51-33.pkl'
    file = open(model_file, 'rb')
    dt_classifier = pickle.load(file)

    dataset_file = 'Corpus/unseen-dataset-29-04-2025 19-22-26.txt'

    data = open(dataset_file, 'r').read().splitlines()

    number_of_datapoints = len(data)
    random_datapoint = secrets.SystemRandom().randint(0, number_of_datapoints)
    print('[+] Random datapoint selected: {data}'.format(data=data[random_datapoint]))
    example = [int(x) for x in data[random_datapoint].split(" ")[:3]]
    # example = [61088644015331496, 906949271799049709, 1164877502751908051]

    print('[+] {c} {e} {n}'.format(c = example[0], e = example[1], n = example[2]))
    print('[+] Performing cryptanalysis now.....')

    prediction = dt_classifier.predict([example])

    if prediction == 1:
        print('[+] N was constructed using \'small\' prime numbers for p and q.')
        small_prime_decryptor(example)
    elif prediction == 2:
        print('[+] N was constructed using the same prime for p and q.')
        same_prime_decryptor(example)
    elif prediction == 3:
        print('[+] N was constructed with non-pime numbers for p and q.')
        non_prime_decryptor(example)
    elif prediction == 4:
        print("[+] N was constructed with close prime numbers for p and q. ")
        close_prime_decryptor(example)
    else:
        print('[!] No weakness found!')


def small_prime_decryptor(cipher):
    print('[+] Factorising n.....')
    p, q = small_factorise_n(cipher[2])
    print('[+] n is the product of {p} and {q}'.format(p=p, q=q))
    print('[+] Calculating Euler Totient Fucnrion of n....')
    phi = phi_of_n(p,q)
    print('[+] Euler Totient Function of n is: {phi}'.format(phi=phi))
    print('[+] Calculating d...')
    d = calculate_d(cipher[1], phi)
    print('[+] {e}^-1 mod {phi} = {d}'.format(e=cipher[1], phi=phi, d=d))
    print('[+] Decrypting Ciphertext...')
    message = decrypt(cipher[0], d, cipher[2])
    print('[+] Decrypted message is (decimal format): {message}'.format(message=message))
    print ('[+] Converting to text.....')
    plaintext = to_text(message)
    print('[+] The Original Message is: {plain}'.format(plain=plaintext))

def same_prime_decryptor(cipher):
    print('[+] Factorising n....')
    p = same_factorise_n(cipher[2])
    q = p
    print('[+] The value of p and q is: {p}'.format(p=p))
    print('[+] Calculating Euler Totient Fucnrion of n....')
    phi = same_phi_of_n(p)
    print('[+] Euler Totient Function of n is: {phi}'.format(phi=phi))
    print('[+] Calculating d...')
    d = calculate_d(cipher[1], phi)
    print('[+] {e}^-1 mod {phi} = {d}'.format(e=cipher[1], phi=phi, d=d))
    print('[+] Decrypting Ciphertext...')
    message = decrypt(cipher[0], d, cipher[2])
    print('[+] Decrypted message is (decimal format): {message}'.format(message=message))
    print ('[+] Converting to text.....')
    plaintext = to_text(message)
    print('[+] The Original Message is: {plain}'.format(plain=plaintext))

def non_prime_decryptor(cipher):
    print('[!] Skipping step for calculating p and q')
    print('[+] Calculating Euler Totient function of n...')
    phi_of_n = non_prime_phi_of_n(cipher[2])
    print('[+] Euler Totient function of n is: {phi}'.format(phi = phi_of_n))
    print('[+] Calculating d....')
    d = calculate_d(cipher[1], phi_of_n)
    print('[+] {e}^-1 mod {phi} = {d}'.format(e=cipher[1], phi=phi_of_n, d=d))
    print('[+] Decrypting ciphertext....')
    message = decrypt(cipher[0], d, cipher[2])
    print('[+] Decrypted message is: {message}'.format(message=message))
    plaintext = to_text(message)
    print('[+] The Original Message is: {plain}'.format(plain=plaintext))

def close_prime_decryptor(cipher):
    print("[+] Using Fermat's factorisation on {n}.".format(n = cipher[2]))
    p, q = fermat_factor(cipher[2])
    
    if p * q == cipher[2]:
        print("[+] Fermat Factors Found of {N}!".format(N = cipher[2]))
        print("[+] {p} and {q}".format(p=p, q=q))
    else:
        print("[-] Fermat Factorisation Failed.")
    
    print('[+] Calculating the Euler Toitent Function of n')
    phi = phi_of_n(p,q)
    print('[+] Phi of N is: {phi}'.format(phi=phi))
    print('[+] Calculating d.....')
    d = calculate_d(cipher[1], phi)
    print('[+] {e}^-1 mod {phi} = {d}'.format(e=cipher[1], phi=phi, d=d))
    print('[+] Decrypting Cipertext...')
    message = decrypt(cipher[0], d, cipher[2])
    print('[+] Decrypted message is: {message}'.format(message=message))
    plaintext = to_text(message)
    print('[+] The Original Message is: {plain}'.format(plain=plaintext))

def to_text(message):
    binary_plaintext = bin(message)[2:]
    m = [binary_plaintext[i:i+7] for i in range(0, len(binary_plaintext)-1, 8)]
    # m = list(filter(None, m))
    # print(m)
    plaintext = ''.join(chr(int(i, 2)) for i in m)
    return plaintext

def decrypt(c, d, n):
    return pow(c,d,n)

def calculate_d(e, phi):
    return pow(e, -1, phi)

def phi_of_n(a,b):
    return (a-1)*(b-1)

def small_factorise_n(N):
    small_primes = []
    n = dec(N)

    with open('Corpus/small_primes-16-03-2025 10-30-01.txt', 'r') as file:
        small_primes = file.read().splitlines()

    for prime in small_primes:
        denom = dec(prime)
        candidate = n/denom
        if candidate % 1 == 0:
            return (int(candidate), int(denom))

def same_factorise_n(N):
    return int(math.sqrt(N))

def same_phi_of_n(p):
    return p * (p - 1)

def non_prime_phi_of_n(n):
    result = n   # Initialize result as n
      
  # Iterate through all prime factors of n
    p = 2
    while p * p<= n :
 
        # Check if p is a prime factor.
        if n % p == 0 :
 
            # If yes, then update n and result
            while n % p == 0 :
                n = n // p
            result = result * (1.0 - (1.0 / float(p)))
        p = p + 1
         
   # If n is prime
    if n > 1 :
        result -= result // n
    return int(result)

def fermat_factor(N):
    if N <= 0:
        return (0,0)
    
    if N % 2 == 0:
        return (N/2, 2)
    
    root_ceil = math.ceil(math.sqrt(N))

    if root_ceil * root_ceil == N:
        return (root_ceil,root_ceil)
    
    while True:
        y1 = (root_ceil * root_ceil) - N
        y = int(math.sqrt(y1))

        if y * y == y1:
            break
        else:
            root_ceil = root_ceil + 1
    
    return (root_ceil - y, root_ceil + y)

if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
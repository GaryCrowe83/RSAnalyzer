import time as t 
import secrets
import datetime
import math 

def main():
    dictonary_file = 'Corpus/Dictionary_english.txt'
    f = open(dictonary_file, 'r')
    words = f.read().splitlines()
    small_words = [i for i in words if len(i) <= 6]
    count = 0
    sample_size = 2500
    sampled_small_words = []
    classifier = 3
    
 
    for i in range(sample_size):
        sampled_small_words.append(secrets.choice(small_words))

    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    small_primes_file = 'Corpus/encrypted_with_non_primes-' + timestamp + '.txt'
    f = open(small_primes_file, 'a+')

    for word in sampled_small_words:
        (public_key, private_key) = non_prime_rsa_generator()
        binary_message = ''.join(format(ord(i), '08b') for i in word)
        message = int(binary_message, 2)
        ciphertext = rsa_encrypt(message, public_key[0], public_key[1])
        f.write('{cipher} {e} {n} {classifier} \n'.format(cipher = ciphertext, e = public_key[0], n = public_key[1], classifier = classifier))
        count += 1

        if count % 1 == 0:
            print('[+] Number of words encrypted with small primes: {count}'.format(count=count) )
    
    f.close()
    # print('[+] Generating RSA Key-Pair')
    # (public_key, private_key) = non_prime_rsa_generator()
    # e = public_key[0]
    # d = private_key[0]
    # n = public_key[1]

    # print('[+] Public Key: {public}'.format(public = public_key))
    # print('[+] Private Key: {private}'.format(private = private_key))
    
    # print('[+] Modulus n: {mod}'.format(mod = n))

    # message = 'ggnore'
    # print('[+] Orginal Message: {message}'.format(message = message))
    # binary_message = ''.join(format(ord(i), '08b') for i in message)
    # print('[+] Input Message (binary format): {binary}'.format(binary = binary_message))
    # # print(binary_message)
    # decimal_message = int(binary_message, 2)
    # print('[+] Input Message (decimal format): {dec}'.format(dec = decimal_message))

    # ciphertext = rsa_encrypt(decimal_message, e, n)
    # plaintext = rsa_decrypt(ciphertext, d, n)

    # print('[+] Encrypted Ciphertext: {cipher}'.format(cipher = ciphertext))
    # print('[+] Decrypted Plaintext (Decimal Format): {plain}'.format(plain = plaintext))

    # binary_plaintext = bin(plaintext)
    # m = [binary_message[i:i+8] for i in range(0, len(binary_plaintext), 8)]
    # m = list(filter(None, m))
    # print(m)
    # decrypted_orignal = ''.join(chr(int(i, 2)) for i in m)
    # # decrypted_orignal = ''

    # # for i in range(0, len(m)):
    # #     print(m[i])
    # #     char = chr(int(m[i],2))
    # #     decrypted_orignal += char
    
    # if message != decrypted_orignal:
    #     print('[!] Input message is of incorrect length! \n[!] Message cannot exceed: {length}'.format(length = ((n.bit_length() + 7) // 8)))

    # print('[+] Decrypted Message: {message}'.format(message = decrypted_orignal))


def non_prime_generator():
    non_prime_file = 'Corpus/non_primes-18-03-2025 20-33-37.txt'
    non_primes = []
    f = open(non_prime_file, 'r')
    non_primes = f.read().splitlines()
    non_primes = list(map(int, non_primes))
    p = secrets.SystemRandom().choice(non_primes)
    q = 0
    
    while True:
        q = secrets.SystemRandom().choice(non_primes)

        if p == q:
            continue
        else:
            break

    return (p,q)

def phi_of_n_non_primes(n):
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

def select_e(phi_of_n):

    while True:
        e = secrets.SystemRandom().randint(2, phi_of_n)

        if math.gcd(e, phi_of_n) == 1:
            return e
        else:
            continue

def non_prime_rsa_generator():
    (p,q) = non_prime_generator()
    n = p*q
    phi_of_n = phi_of_n_non_primes(n)
    e = select_e(phi_of_n)
    d = pow(e, -1, phi_of_n)

    public_key = [e,n]
    private_key = [d,p,q]

    return (public_key, private_key)


def rsa_encrypt(message, e, n):
    return pow(message, e, n)

def rsa_decrypt(message, d, n):
    return pow(message, d, n)


if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
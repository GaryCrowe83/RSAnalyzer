import time as t 
import secrets
import math
import datetime

def main():
    dictonary_file = 'Corpus/Dictionary_english.txt'
    f = open(dictonary_file, 'r')
    words = f.read().splitlines()
    small_words = [i for i in words if len(i) <= 8]
    count = 0
    sample_size = 10000
    sampled_small_words = []
    classifier = 2
    
 
    for i in range(sample_size):
        sampled_small_words.append(secrets.choice(small_words))

    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %H-%M-%S") 
    small_primes_file = 'Corpus/encrypted_with_same_primes-' + timestamp + '.txt'
    f = open(small_primes_file, 'a+')

    for word in sampled_small_words:
        (public_key, private_key) = same_prime_rsa_generator()
        binary_message = ''.join(format(ord(i), '08b') for i in word)
        message = int(binary_message, 2)
        ciphertext = rsa_encrypt(message, public_key[0], public_key[1])
        f.write('{cipher} {e} {n} {classifier} \n'.format(cipher = ciphertext, e = public_key[0], n = public_key[1], classifier = classifier))
        count += 1

        if count % 1 == 0:
            print('[+] Number of words encrypted with the same primes: {count}'.format(count=count) )
    
    f.close()

    # (public_key, private_key) = same_prime_rsa_generator()
    # e = public_key[0]
    # d = private_key[0]
    # n = public_key[1]
    # p = private_key[1]
    # q = private_key[2]
    
    # print('[+] Expononent e: {e}'.format(e=e))
    # print('[+] Expononent d: {d}'.format(d=d))
    # print('[+] Modulus n: {mod}'.format(mod = n))
    # print('[+] P is: {p}'.format(p=private_key[1]))
    # print('[+] Q is: {q}'.format(q=private_key[2]))
    # print('[+] Phi of n is: {phi}'.format(phi=phi_of_n_primes(p,q)))

    # message = 'HHHHH'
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

    # binary_plaintext = bin(plaintext)[2:]
    # m = [binary_plaintext[i:i+7] for i in range(0, len(binary_plaintext)-1, 8)]
    # # m = list(filter(None, m))
    # print(m)
    # decrypted_orignal = ''.join(chr(int(i, 2)) for i in m)
    # # decrypted_orignal = ''

    # # for i in range(0, len(m)):
    # #     print(m[i])
    # #     char = chr(int(m[i],2))
    # #     decrypted_orignal += char
    
    # # if message != decrypted_orignal:
    # #     print('[!] Input message is of incorrect length! \n[!] Message cannot exceed: {length}'.format(length = ((n.bit_length() + 7) // 8)))

    # print('[+] Decrypted Message: {message}'.format(message = decrypted_orignal))



def same_prime_generator():
    same_prime_file = 'Corpus/same_primes-16-03-2025 21-39-50.txt'
    same_primes = []
    f  = open(same_prime_file, 'r')
    same_primes = f.read().splitlines()
    same_primes = list(map(int, same_primes))
    # print('Same Primes {primes}: \n'.format(primes = same_primes[0]))
    p = secrets.SystemRandom().choice(seq=same_primes)
    q = p
    return [p, q]

def phi_of_n_primes(a,b):
    return a*(b-1)

def select_e(phi_of_n):

    while True:
        e = secrets.SystemRandom().randint(2, phi_of_n)

        if math.gcd(e, phi_of_n) == 1:
            return e
        else:
            continue

def same_prime_rsa_generator():
    (p,q) = same_prime_generator()
    n = p*q
    phi_of_n = phi_of_n_primes(p,q)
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
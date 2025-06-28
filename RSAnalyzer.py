import math
import pickle
import numpy as np
from decimal import Decimal as dec

def main():
    print("------------Welcome to RSAnalyzer----------------")
    try:
        while True:
            print("[+] What would you like to do?")
            print("[?] Analyze (A) \n[?] Quit (Q) \n[?] Help (H)")
            choice = input("[> ").lower()
            
            if choice == 'q' or choice == 'quit':
                print("[!] Exiting RSAnalyzer")
                exit()
            elif choice == 'a' or choice == 'analyze':
                print("[+] Please provide input:")
                cipher = input("[> ")
                rsa_analyzer(cipher)
            elif choice == 'h' or choice == 'help':
                print("[+] RSAnalyzer is a designed to use machine learning to analyze text that has been encrypted with a weak RSA public key and decrypt it!")
                print("[-] The input to be analyzed is to be input all on the same line and has three parts separated with a ' '.")
                print("[-] The first input will be encrypted text.")
                print("[-] The second input will be the exponent used for encryption")
                print("[+] The third input will be the modulus used for encryption/decryption")

                
                while True:
                    decision = input("[?] Do you want to continue(Y/N)? \n[> ").lower()

                    if decision == 'y':
                        break
                    elif decision == 'n':
                        exit()
                    else:
                        continue
            else:
                print("[-] Unknown input please try again.")
                continue
    except:
        exit()


def rsa_analyzer(cipher):
    sample = cipher.split()
    sample = [int(x) for x in sample]
    sample = np.array(sample).reshape(1,-1)
    
    print("[+] Select a machine learning model to analyse with")
    print("[?] Decision Tree (DT)")
    print("[?] Random Forest (RF)")
    print("[?] Support Vector Machine (SVM)")
    print("[?] Neural Network (NN)")
    method = input("[> ").lower()
    


    if method == 'dt':
        dt_analyser(sample)
    elif method == 'rf': 
        rf_analyser(sample)
    elif method == 'svm':
        svm_analyser(sample)
    elif method == 'nn':
        nn_analyser(sample)
    else:
        print("[!] Invalid input. please try again\n")
    

    print("[?] You like to continue using RSAnalyzer? (Y/N)")
    answer = input("[> ").lower()

    if answer == 'y':
        pass
    elif answer == 'n':
        print("[+] Goodbye!")
        exit()
    else:
        print("[!] Unrecognised input!")
        

def dt_analyser(cipher):
    print('[+] Loading model')
    model_file = 'RSAnalyzer/models/decision_trees/decision_tree-18-06-2025 21-06-32.pkl'
    file = open(model_file, 'rb')
    dt_classifier = pickle.load(file)
    print('[+] Model Loaded!')

    print('[+] {c} {e} {n}'.format(c = cipher[0][0], e = cipher[0][1], n = cipher[0][2]))
    print('[+] Performing cryptanalysis now.....')

    prediction = dt_classifier.predict(cipher)

    if prediction == 1:
        print('[+] N was constructed using \'small\' prime numbers for p and q.')
        small_prime_decryptor(cipher)
    elif prediction == 2:
        print('[+] N was constructed using the same prime for p and q.')
        same_prime_decryptor(cipher)
    elif prediction == 3:
        print('[+] N was constructed with non-pime numbers for p and q.')
        non_prime_decryptor(cipher)
    elif prediction == 4:
        print("[+] N was constructed with close prime numbers for p and q. ")
        close_prime_decryptor(cipher)
    else:
        print('[!] No weakness found!')

def rf_analyser(cipher):
    print("[+] Loading model...")
    model_file = 'RSAnalyzer/models/Random_Forest/random_forest-21-06-2025 08-39-26.pkl'
    file = open(model_file, 'rb')
    rf_classifier = pickle.load(file)
    print("[+] Model Loaded!")

    cipher = np.array(cipher).reshape(1,-1)

    print('[+] {c} {e} {n}'.format(c = cipher[0][0], e = cipher[0][1], n = cipher[0][2]))
    print('[+] Performing cryptanalysis now.....')

    prediction = rf_classifier.predict(cipher)
    print(prediction)


    if prediction == 1:
        print('[+] N was constructed using \'small\' prime numbers for p and q.')
        small_prime_decryptor(cipher)
    elif prediction == 2:
        print('[+] N was constructed using the same prime for p and q.')
        same_prime_decryptor(cipher)
    elif prediction == 3:
        print('[+] N was constructed with non-pime numbers for p and q.')
        non_prime_decryptor(cipher)
    elif prediction == 4:
        print("[+] N was constructed with close prime numbers for p and q. ")
        close_prime_decryptor(cipher)
    else:
        print('[!] No weakness found!')

def svm_analyser(cipher):
    print("[+] Loading model...")
    model_file = 'RSAnalyzer/models/SVMs/svm_rbf_ovo-16-06-2025 20-12-04.pkl'
    file = open(model_file, 'rb')
    svm_classifier = pickle.load(file)

    prediction = svm_classifier.predict(cipher)

    if prediction == 1:
        print('[+] N was constructed using \'small\' prime numbers for p and q.')
        small_prime_decryptor(cipher)
    elif prediction == 2:
        print('[+] N was constructed using the same prime for p and q.')
        same_prime_decryptor(cipher)
    elif prediction == 3:
        print('[+] N was constructed with non-pime numbers for p and q.')
        non_prime_decryptor(cipher)
    elif prediction == 4:
        print("[+] N was constructed with close prime numbers for p and q. ")
        close_prime_decryptor(cipher)
    else:
        print('[!] No weakness found!')


def nn_analyser(cipher):
    print("[+] Loading model...")
    model_file = 'RSAnalyzer/models/Neural_Networks/nn_adam-21-06-2025 10-23-19.pkl'
    file = open(model_file, 'rb')
    nn_classifier = pickle.load(file)

    prediction = nn_classifier.predict(cipher)

    if prediction == 1:
        print('[+] N was constructed using \'small\' prime numbers for p and q.')
        small_prime_decryptor(cipher)
    elif prediction == 2:
        print('[+] N was constructed using the same prime for p and q.')
        same_prime_decryptor(cipher)
    elif prediction == 3:
        print('[+] N was constructed with non-pime numbers for p and q.')
        non_prime_decryptor(cipher)
    elif prediction == 4:
        print("[+] N was constructed with close prime numbers for p and q. ")
        close_prime_decryptor(cipher)
    else:
        print('[!] No weakness found!')

def small_prime_decryptor(cipher):
    print('[+] Factorising n.....')
    p, q = small_factorise_n(cipher[0][2])
    print('[+] n is the product of {p} and {q}'.format(p=p, q=q))
    print('[+] Calculating Euler Totient Fucnrion of n....')
    phi = phi_of_n(p,q)
    print('[+] Euler Totient Function of n is: {phi}'.format(phi=phi))
    print('[+] Calculating d...')
    d = calculate_d(cipher[0][1], phi)
    print('[+] {e}^-1 mod {phi} = {d}'.format(e=cipher[0][1], phi=phi, d=d))
    print('[+] Decrypting Ciphertext...')
    message = decrypt(cipher[0][0], d, cipher[0][2])
    print('[+] Decrypted message is (decimal format): {message}'.format(message=message))
    print ('[+] Converting to text.....')
    plaintext = to_text(message)
    print('[+] The Original Message is: {plain}'.format(plain=plaintext))

def same_prime_decryptor(cipher):
    print('[+] Factorising n....')
    p = same_factorise_n(cipher[0][2])
    q = p
    print('[+] The value of p and q is: {p}'.format(p=p))
    print('[+] Calculating Euler Totient Function of n....')
    phi = same_phi_of_n(p)
    print('[+] Euler Totient Function of n is: {phi}'.format(phi=phi))
    print('[+] Calculating d...')
    d = calculate_d(cipher[0][1], phi)
    print('[+] {e}^-1 mod {phi} = {d}'.format(e=cipher[1], phi=phi, d=d))
    print('[+] Decrypting Ciphertext...')
    message = decrypt(cipher[0][0], d, cipher[0][2])
    print('[+] Decrypted message is (decimal format): {message}'.format(message=message))
    print ('[+] Converting to text.....')
    plaintext = to_text(message)
    print('[+] The Original Message is: {plain}'.format(plain=plaintext))

def non_prime_decryptor(cipher):
    print('[!] Skipping step for calculating p and q')
    print('[+] Calculating Euler Totient function of n...')
    phi_of_n = non_prime_phi_of_n(cipher[0][2])
    print('[+] Euler Totient function of n is: {phi}'.format(phi = phi_of_n))
    print('[+] Calculating d....')
    d = calculate_d(cipher[0][1], phi_of_n)
    print('[+] {e}^-1 mod {phi} = {d}'.format(e=cipher[0][1], phi=phi_of_n, d=d))
    print('[+] Decrypting ciphertext....')
    message = decrypt(cipher[0][0], d, cipher[0][2])
    print('[+] Decrypted message is: {message}'.format(message=message))
    plaintext = to_text(message)
    print('[+] The Original Message is: {plain}'.format(plain=plaintext))

def close_prime_decryptor(cipher):
    print("[+] Using Fermat's factorisation on {n}.".format(n = cipher[0][2]))
    p, q = fermat_factor(cipher[0][2])
    
    if p * q == cipher[0][2]:
        print("[+] Factors of {N} found!".format(N = cipher[0][2]))
        print("[+] {p} and {q}".format(p=p, q=q))
    else:
        print("[-] Fermat Factorisation Failed.")
    
    print('[+] Calculating the Euler Toitent Function of n')
    phi = phi_of_n(p,q)
    print('[+] Phi of N is: {phi}'.format(phi=phi))
    print('[+] Calculating d.....')
    d = calculate_d(int(cipher[0][1]), phi)
    print('[+] {e}^-1 mod {phi} = {d}'.format(e=cipher[0][1], phi=phi, d=d))
    print('[+] Decrypting Cipertext...')
    message = decrypt(int(cipher[0][0]), d, int(cipher[0][2]))
    print('[+] Decrypted message is: {message}'.format(message=message))
    plaintext = to_text(message)
    print('[+] The Original Message is: {plain}'.format(plain=plaintext))

def small_factorise_n(N):
    small_primes = []
    n = dec(int(N))

    with open('Corpus/small_primes-16-03-2025 10-30-01.txt', 'r') as file:
        small_primes = file.read().splitlines()

    for prime in small_primes:
        denom = dec(prime)
        candidate = n/denom
        if candidate % 1 == 0:
            return (int(candidate), int(denom))

def same_factorise_n(N):
    print(int(math.sqrt(N)))
    return int(math.sqrt(N))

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

def phi_of_n(p,q):
    return (p-1)*(q-1)

def same_phi_of_n(p):
    return p * (p - 1)

def non_prime_phi_of_n(n):
    result = n 
    p = 2
    while p * p<= n :
        if n % p == 0 :
            while n % p == 0 :
                n = n // p
            result = result * (1.0 - (1.0 / float(p)))
        p = p + 1
         
    if n > 1 :
        result -= result // n
    return int(result)

def calculate_d(e, phi):
    try:
        RES = pow(int(e), -1, phi)
        return RES
    except ValueError as err:
        print("Error {error}".format(error = err))
        return None


def decrypt(c,d,n):
    return pow(int(c),d,int(n))

def to_text(message):
    binary_plaintext = bin(message)[2:]
    m = [binary_plaintext[i:i+7] for i in range(0, len(binary_plaintext)-1, 8)]
    # m = list(filter(None, m))
    # print(m)
    plaintext = ''.join(chr(int(i, 2)) for i in m)
    return plaintext

if __name__ == '__main__':
    main()
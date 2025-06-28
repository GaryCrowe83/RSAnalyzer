import time as t 

def main():
    dataset_set_file = 'Corpus/dataset-29-05-2025 22-30-12.txt'
    f = open(dataset_set_file, 'r')
    data_set = f.read().splitlines()
    distro = [0,0,0,0]
    target = 10000

    for x in range(0,target):
        data_set[x] = data_set[x].split(" ")

    
    print(data_set[21][3])

    for i in range(0, target):
        if int(data_set[i][3]) == 1:
            distro[0] += 1
        elif int(data_set[i][3]) == 2:
            distro[1] += 1
        elif int(data_set[i][3]) == 3:
            distro[2] += 1
        elif int(data_set[i][3]) == 4:
            distro[3] += 1
        else:
            continue
    
    print('[+] Numerical distribution: {distribution}'.format(distribution = distro))
    distro_percent = [0,0,0,0]
    
    for i in range(0, len(distro)): 
        distro_percent[i] = (distro[i]/target)*100

    print('[+] Percent distribution: {distribution}'.format(distribution = distro_percent))

if __name__ == '__main__':
    start_time = t.time()
    main()
    end_time = t.time() - start_time
    print('[+] Time to execute: ' + str(end_time) + ' seconds')
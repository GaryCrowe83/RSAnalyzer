# import os
# import pandas as pd
# from sklearn.tree import DecisionTreeClassifier # Import Decision Tree Classifier
# from sklearn.model_selection import train_test_split # Import train_test_split function
# from sklearn import metrics #Import scikit-learn metrics module for accuracy calculation

# file_name = 'Corpus\\dataset-21-03-2025 23-35-58.txt\\'
# file_path = os.path.realpath(os.path.join(os.getcwd(), os.path.dirname(file_name)))
# file = '{path}\{file}'.format(path=file_path, file=file_name)
# data_file = open(file_path, 'r')
# data = data_file.read().splitlines()

# line_count = 0

# for line in data:
#     line_count = line_count + 1
# print(line_count)

# for x in range(0, line_count):
#     data[x] = data[x].split()

# for x in range(0, line_count):
#     for y in range(0, len(data[x])):
#         data[x][y] = int(data[x][y])

# column_names = ['ciphertext', 'e', 'n' 'weakness']
# df = pd.DataFrame(data, columns=column_names)


import pickle
from sklearn import metrics 
import pandas as pd
model_file = 'models\decision_tree-29-03-2025 22-44-12.pkl'
data_file = 'Corpus\dataset-21-03-2025 22-36-57.txt'

model = open(model_file, 'rb')
DT_classifier = pickle.load(model)
file = open(data_file, 'r')
data = file.read().splitlines()

line_count = 0

for line in data:
    line_count = line_count + 1

for x in range(0, line_count):
    data[x] = data[x].split()

for x in range(0, line_count):
    for y in range(0, len(data[x])):
        data[x][y] = int(data[x][y])

X_Test = data
y_test = []

for i in range(0, line_count):
    y_test.append(X_Test[i].pop())


y_pred = DT_classifier.predict(X_Test)
print('[+] Predictions Complete!')

model_accuracy = metrics.accuracy_score(y_test, y_pred)
print("Accuracy: {accuracy}".format(accuracy=model_accuracy))

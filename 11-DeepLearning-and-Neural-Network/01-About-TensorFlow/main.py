# from sklearn.linear_model import Perceptron              # This helps to import the Perceptron
# from sklearn.datasets import make_classification         # This helps to maek synthetic data
# from sklearn.model_selection import train_test_split     # This is similar to StratifiedShuffleSplit, used for train-test spliting

# x, y = make_classification(n_samples = 1000, n_features = 10, n_classes = 2, random_state = 42)

# x_train, x_test, y_train, y_test = train_test_split(x, y, random_state = 42)

# clf = Perceptron(
#     max_iter = 1000,     # Maximum Iterations
#     eta0 = 0.1,          # Learning Rate
#     random_state = 42,   # Seed
#     tol = 1e-3,          # Tolorence: Stop if the answer is less than this value (1e-3 = 10^(-3))
#     shuffle = True       # After each Epoch
# )

# clf.fit(x_train, y_train)

# accuracy = clf.score(x_test, y_test)
# print(f"Accuracy: {accuracy}")

import tensorflow as tf
print(tf.config.list_physical_devices('GPU'))
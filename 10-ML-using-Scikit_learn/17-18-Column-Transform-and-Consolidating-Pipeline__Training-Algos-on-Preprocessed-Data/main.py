# Loading all the necessary libraries
import pandas as pd                                                     # For data manipulation
import numpy as np                                                      # For numerical (Array specific operations)
from sklearn.model_selection import StratifiedShuffleSplit              # For shuffling the dataset used for Train and Test sets
from sklearn.pipeline import Pipeline                                   # For creating Pipelines
from sklearn.compose import ColumnTransformer                           # To perform Specific transformations on seperate seperate columns
from sklearn.impute import SimpleImputer                                # For filings the missing values(data points) of data
from sklearn.preprocessing import StandardScaler, OneHotEncoder         # StandardScaler: For transforming the data b/w 0 and 1
                                                                        # OneHotEncoder: Creates a column for each non-numerical column. Each column is either 0 or 1 based on there persence in  data.
from sklearn.linear_model import LinearRegression                       # For applying Linear Regression (as our Algorithm) on the data.
from sklearn.tree import DecisionTreeRegressor                          # For applying DecisionTree Regressor (as our Algorithm) on the data.
from sklearn.ensemble import RandomForestRegressor                      # For applying RandomForest Regressor (as our Algorithm) on the data.
from sklearn.metrics import root_mean_squared_error                     # For finding the root mean square error.
from sklearn.model_selection import cross_val_score                     # Cross-validation helps us evaluate how a model generalizes to new data without needing to touch the test set.
                                                                        
                                                                        # What is Cross-Validation?
                                                                        # Instead of training the model once and evaluating on a holdout set, 
                                                                        # k-fold cross-validation splits the training data into k folds (typically 10), trains the model on k-1 folds, 
                                                                        # and validates it on the remaining fold. This process repeats k times.


# Loading the Data
housing = pd.read_csv("housing.csv")

# Creating a Stratified test set
housing["income_cat"] = pd.cut(housing['median_income'], 
                               bins = [0.0, 1.5, 3.0, 4.5, 6.0, np.inf],
                               labels = [1, 2, 3, 4, 5])
# For shuffeling the dataset, first we must have to make the category wise, then we will apply the StratiedShuffleSplit function on those labels (where bins are available) 
# and finally we will delete the category column from both train and test sets.

split = StratifiedShuffleSplit(n_splits = 1, test_size = 0.2, random_state = 42)
# n_split: Specifies that we want to create one split (one training and one test set).
# test_size = 0.2: means we want to keep testing set on 20% od the data only.
# random_state = 42: this is actually seeding, so the data don't get change in every run.

for train_index, test_index in split.split(housing, housing["income_cat"]):  # train_index, test_index: These are NumPy arrays containing the indices of the rows that will be assigned to the train and test set.
    strat_train_set = housing.loc[train_index].drop("income_cat", axis = 1)  # .drop('income_cat', axis=1) removes the ‘income_cat’ column from the training set.
    strat_test_set = housing.loc[test_index].drop("income_cat", axis = 1)    # .drop('income_cat', axis=1) removes the ‘income_cat’ column from the testing set.

# Working on copy of training data
housing = strat_train_set.copy()

# Seperate features and labels
housing_labels = housing["median_house_value"].copy()    # To store the median values seperately.
housing = housing.drop("median_house_value", axis = 1)

# print(housing, housing_labels)


# Seperating the numerical and categorical columns
num_attribs = housing.drop("ocean_proximity", axis = 1).columns.tolist()   # We are dropping this column coz this is the only categorical column in our housing, and returns in a list format.
cat_attribs = ["ocean_proximity"]


# Making the pipeline fofr numerical columns
num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy = "median")),
    ("scaler", StandardScaler())
])

# Making a categorical pipeline
cat_pipeline = Pipeline([
    ("onehot", OneHotEncoder(handle_unknown = "ignore"))   # handle_unknown = "ignore" means it will ignore the values which are unknown, like if a value comes which was not in the training set, then it will ignore it.
])


# Making a full pipeline
full_pipeline = ColumnTransformer([
    ("num", num_pipeline, num_attribs),   # applying num pipeline on num attributes list
    ("cat", cat_pipeline, cat_attribs)    # applying cat pipeline on cat attributes list
    # on this pipeline, we can do fit_transform
])


# Transforming the data
housing_prepared = full_pipeline.fit_transform(housing)
# print(housing_prepared.shape)      # This line is used for checking the shape of the numpy array


# Training using Linear Regression Model
lin_reg = LinearRegression()
lin_reg.fit(housing_prepared, housing_labels)
lin_preds = lin_reg.predict(housing_prepared)
lin_rmses = -cross_val_score(lin_reg, housing_prepared, housing_labels, scoring = "neg_root_mean_squared_error", cv = 10)
# Cross-validate with 10-fold CV, scoring negative RMSE (higher = better)
# Negating because cross_val_score returns negative scores for loss metrics
print("RMSEs for Linear Regression Model: ")
print(pd.Series(lin_rmses))
print("\n")


# Training using Decision Tree Regressor Model
dec_tree_reg = DecisionTreeRegressor()
dec_tree_reg.fit(housing_prepared, housing_labels)
dec_tree_preds = dec_tree_reg.predict(housing_prepared)
dec_tree_rmses = -cross_val_score(dec_tree_reg, housing_prepared, housing_labels, scoring = "neg_root_mean_squared_error", cv = 10)
# Cross-validate with 10-fold CV, scoring negative RMSE (higher = better)
# Negating because cross_val_score returns negative scores for loss metrics
print("RMSEs for Decision Tree Model: ")
print(pd.Series(dec_tree_rmses))
print("\n")


# Training using RandomForest Regressor Model
ran_for_reg = RandomForestRegressor()
ran_for_reg.fit(housing_prepared, housing_labels)
ran_for_preds = ran_for_reg.predict(housing_prepared)
ran_for_rmses = -cross_val_score(ran_for_reg, housing_prepared, housing_labels, scoring = "neg_root_mean_squared_error", cv = 10)
# Cross-validate with 10-fold CV, scoring negative RMSE (higher = better)
# Negating because cross_val_score returns negative scores for loss metrics
print("RMSEs for RandomForest Model: ")
print(pd.Series(ran_for_rmses))
print("\n")




print("\nExecuted Till Here.")





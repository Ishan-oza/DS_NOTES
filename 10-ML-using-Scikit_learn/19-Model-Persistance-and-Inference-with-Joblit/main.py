# Loading all the necessary libraries
import os
import joblib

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


MODEL_FILE = "model.pkl"           # This file is a pickle file used to store the training of the model in binary format, and allows to read by joblib
PIPELINE_FILE = "pipeline.pkl"     # This file is also a pickle file used to store the training of the model in binary format, and allows to read by joblib

def build_pipeline(num_attribs, cat_attribs):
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

    return full_pipeline

if not os.path.exists(MODEL_FILE):
    # If MODEL_FILE not exists, so we have to train our model.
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
        housing.loc[test_index].drop("income_cat", axis = 1).to_csv("input.csv", index = False)   # This line selects the test indices and save it to input.csv which will be used as input of our model.
        housing = housing.loc[train_index].drop("income_cat", axis = 1)  # .drop('income_cat', axis=1) removes the ‘income_cat’ column from the training set.

    
    # Seperate features and labels
    housing_labels = housing["median_house_value"].copy()    # To store the median values seperately.
    housing_features = housing.drop("median_house_value", axis = 1)

    # Seperating the numerical and categorical columns
    num_attribs = housing_features.drop("ocean_proximity", axis = 1).columns.tolist()   # We are dropping this column coz this is the only categorical column in our housing, and returns in a list format.
    cat_attribs = ["ocean_proximity"]

    pipeline = build_pipeline(num_attribs, cat_attribs)
    housing_prepared = pipeline.fit_transform(housing_features)

    # Training our model
    model = RandomForestRegressor()
    model.fit(housing_prepared, housing_labels)

    joblib.dump(model, MODEL_FILE)         # This line will put the training data in the MODEL_FILE for future use
    joblib.dump(pipeline, PIPELINE_FILE)   # This line will put the built pipeline in the PIPELINE_FILE for future use
    
    print("Model is trained. Congrats!")
    print("Now run again this whole code to get the predictions.")

else:
    # Now we will do Inference: use the existing traaining data for predictions.
    model = joblib.load(MODEL_FILE)
    pipeline = joblib.load(PIPELINE_FILE)

    # Here we will take the input CSV file
    input_data = pd.read_csv("input.csv")
    transformed_input = pipeline.transform(input_data)      # Apply the pipeline on input_data
    predictions = model.predict(transformed_input)          # Apply model (i.e. predictions) on transformed_input

    input_data["median_house_value"] = predictions          # Put all the predictions in this column of input_data variable

    input_data.to_csv("output.csv", index = False)
    print("Inference is complete, results saved to output.csv. \nChill!")


    
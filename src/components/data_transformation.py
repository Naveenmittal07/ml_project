import sys 
import os
from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.exception import CustomException
from src.logger import logging
from src.utils import save_object

@dataclass
class DataTransformationConfig:
    transformer_obj_file_path  = os.path.join('artifacts', "preprocessor.pkl")


class DataTransformation :

    def __init__(self):
        self.data_transformation_config = DataTransformationConfig()

    def get_data_transformer_obj(self):
        logging.info("transformation of data started")
        try:
            numerical_cols = ['writing_score', 'reading_score']
            categorical_cols = [
                'gender',
                'race_ethnicity',
                'lunch',
                'test_preparation_course',
                'parental_level_of_education'
            ]

            num_pipeline = Pipeline(
                steps = [
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler())
                ]
            )
            logging.info("numerical columns featuring completed")

            cat_pipeline = Pipeline(
                steps=[
                    ("imputer", SimpleImputer(strategy="most_frequent")),
                    ("OHE", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
                    ("scaler", StandardScaler())
                ]
            )
            logging.info("categorical columns featuring completed")

            transformer = ColumnTransformer(
                [
                    ("num_pipeline", num_pipeline, numerical_cols),
                    ("cat_pipeline", cat_pipeline, categorical_cols)
                ]
            )
            return transformer

        except Exception as e:
            raise CustomException(e, sys)

    def initiate_data_transformation(self, train_path, test_path):

        try:
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)

            logging.info("Reading train and test data completed")

            logging.info("obtaining transfomer Object")

            transformer_obj = self.get_data_transformer_obj()

            target_column_name = "math_score"
            numerical_cols = ['writing_score', 'reading_score']

            input_features_train_df = train_df.drop(columns=[target_column_name])
            target_features_train_df = train_df[target_column_name]

            input_features_test_df = test_df.drop(columns=[target_column_name])
            target_features_test_df = test_df[target_column_name]

            logging.info(f"Applying preprocessing object on training dataframe and testing dataframe.")

            input_feature_train_transform = transformer_obj.fit_transform(input_features_train_df)
            input_feature_test_transform = transformer_obj.transform(input_features_test_df)

            train_arr = np.c_[
                input_feature_train_transform, np.array(target_features_train_df)
            ]

            test_arr = np.c_[
                input_feature_test_transform, np.array(target_features_test_df)
            ]

            logging.info(f"Saved preprocessing object")

            save_object(
                file_path = self.data_transformation_config.transformer_obj_file_path,      
                obj = transformer_obj
            )

            return(
                train_arr,
                test_arr,
                self.data_transformation_config.transformer_obj_file_path,
            )

        except Exception as e:
            raise CustomException(e, sys)

import sys
import os
import pandas as pd
import sklearn

from src.exception import CustomException
from src.utils import load_object


class PredictPipeline:
    def __init__(self):
        pass

    def predict(self, features):
        try:
            print(
                "Current Scikit-learn Version:",
                sklearn.__version__
            )

            model_path = os.path.join(
                "artifacts",
                "model.pkl"
            )

            preprocessor_path = os.path.join(
                "artifacts",
                "preprocessor.pkl"
            )

            print("Before Loading Model and Preprocessor")

            # Load trained model
            model = load_object(
                file_path=model_path
            )

            # Load trained preprocessor
            preprocessor = load_object(
                file_path=preprocessor_path
            )

            print("Model Loaded Successfully")
            print("Preprocessor Loaded Successfully")

            # Validate input data
            if not isinstance(features, pd.DataFrame):
                raise ValueError(
                    "Input features must be a pandas DataFrame"
                )

            if features.empty:
                raise ValueError(
                    "Input DataFrame is empty"
                )

            # Transform input data
            print("Before Preprocessing")

            data_scaled = preprocessor.transform(
                features
            )

            print("After Preprocessing")

            # Generate predictions
            print("Before Prediction")

            preds = model.predict(
                data_scaled
            )

            print("Prediction Completed Successfully")

            return preds

        except Exception as e:
            print("Prediction Error:", str(e))

            raise CustomException(e, sys)


class CustomData:

    def __init__(
        self,
        gender: str,
        race_ethnicity: str,
        parental_level_of_education: str,
        lunch: str,
        test_preparation_course: str,
        reading_score: int,
        writing_score: int
    ):

        self.gender = gender

        self.race_ethnicity = race_ethnicity

        self.parental_level_of_education = (
            parental_level_of_education
        )

        self.lunch = lunch

        self.test_preparation_course = (
            test_preparation_course
        )

        self.reading_score = reading_score

        self.writing_score = writing_score

    def get_data_as_data_frame(self):

        try:

            custom_data_input_dict = {
                "gender": [self.gender],

                "race_ethnicity": [
                    self.race_ethnicity
                ],

                "parental_level_of_education": [
                    self.parental_level_of_education
                ],

                "lunch": [self.lunch],

                "test_preparation_course": [
                    self.test_preparation_course
                ],

                "reading_score": [
                    self.reading_score
                ],

                "writing_score": [
                    self.writing_score
                ],
            }

            df = pd.DataFrame(
                custom_data_input_dict
            )

            return df

        except Exception as e:

            raise CustomException(e, sys)
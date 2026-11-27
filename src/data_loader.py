#Importing Libraries

import pandas as pd
from pathlib import Path

def load_csv(file_path):
    # Loads a CSV file and returns a Pandas DataFrame
    
    file_path = Path(file_path)

    # Checking whether the file exists
    
    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {file_path}"
        )
    
    # Checking file extension
    
    if file_path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported right now")
    
    try:
        df = pd.read_csv(file_path)

    except pd.errors.EmptyDataError:
        raise ValueError("The file is empty")

    except pd.errors.ParserError:
        raise ValueError("Unable to parse the CSV file")

    # Check whether the dataset  has records

    if df.empty:
        raise ValueError("The dataset contains no records.")

    return df

def validate_dataframe(df):
    """
    Performs basic validation on the DataFrame
    """

    if not isinstance(df,pd.DataFrame):
        raise TypeError("Input must be a Panda DataFrame.")

    if df.empty:
        raise ValueError("Dataset is empty")

    if len(df.columns) == 0:
        raise ValueError("Dataset has no columns")

    return True

def  get_dataset_overview(df):
    """
    Generates a basic summary of the dataset
    """

    validate_dataframe(df)

    overview = {
        "rows": df.shape[0],
        "columns" : df.shape[1],
        "column_names": df.columns.tolist(),
         "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum())
    }

    return overview


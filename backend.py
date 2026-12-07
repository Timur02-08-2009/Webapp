import pandas as pd


# read the csv file
def create_df(file):
    df = pd.read_csv(file)
    return df


# cleaning the data
def clean_data(df):
    # remove rows with no zip code
    df = df.dropna(subset=["zipcode"])

    # remove zip codes that are nonreal
    df = df[df["zipcode"] > 19100]

    return df


# count the potholes in each zip code
def count_zips(df):
    counts = df["zipcode"].astype(str).value_counts()
    return counts

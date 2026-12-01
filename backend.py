import streamlit as st  
import pandas as pd

def create_df(file):
    df = pd.read_csv(file)
    return df

def show_data():
    return [1, "Damages cars, it can cause many accidents, and it can cause injuries to pedestrians."]
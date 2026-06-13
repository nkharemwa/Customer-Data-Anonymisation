import pandas as pd 
import numpy as np
import openpyxl


def anonymise_data(df, cols):
    for col_name in cols:
        keys = {cats: i for i, cats in enumerate(df[col_name].unique())}
        df[col_name] = df[col_name].apply(lambda x: keys[x])
    return df

df = pd.read_excel('C:\\Users\\HomePC\\Documents\\Career\\Forage\\Spreadsheets-Workboks\\Commonwealth_Bank\\mobile_customers.xlsx')
cols = ['email', 'address', 'birthdate', 'credit_card_number', 'credit_card_security_code', 'name', 'username', 'current_location', 'residence']

df = anonymise_data(df, cols)
df.to_csv('C:\\Users\\HomePC\\Documents\\Career\\Forage\\Spreadsheets-Workboks\\Commonwealth_Bank\\mobile_customers_anonymised.csv', index=False)

print(df.head())
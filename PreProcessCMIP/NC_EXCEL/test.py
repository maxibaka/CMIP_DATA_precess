import os
import re
import numpy as np
import pandas as pd
import xarray as xr
from datetime import datetime

from openpyxl import load_workbook

# Define the path to your Excel file
excel_path = r'E:\WRF\CMIP_Data\avg_pressure_2024.xlsx'
df = pd.read_excel(excel_path, sheet_name='BCC-CSM', engine='openpyxl')

# Find the row index where the 'level' column has the value 100000
row_index = df[df['level'] == 10000].index[0]
print(row_index)
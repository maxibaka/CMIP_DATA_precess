import os
import re
import numpy as np
import pandas as pd
import xarray as xr
from datetime import datetime

from openpyxl import load_workbook






excel_path=r'E:\WRF\CMIP_Data\avg_single.xlsx'
excel_avg_path=r'E:\WRF\CMIP_Data\avg_GCMs_single.xlsx'
sheets=['BCC-CSM','CanESM5','GFDL-CM','MPIESM-AMO']
single_variables=['uas','vas','tas','psl','ps','ts','tsl','mrsos']
for var in single_variables:
    print(f'processing {var}')
    sum_var=0
    for sheet in sheets:
        print(f'processing {sheet}')
        df = pd.read_excel(excel_path, sheet_name=sheet, engine='openpyxl')
        # 找出变量在哪一列
        row_index = df[df['date'] == 'Difference'].index[0]
        var_value = df.at[row_index, var]
        sum_var=sum_var+var_value
        print(f'{var_value}')
    avg_var=sum_var/4
    df_AVG = pd.read_excel(excel_avg_path, engine='openpyxl')
    AVG_row_index = df_AVG[df_AVG['date'] == 'increase_avg'].index[0]
    df_AVG.at[AVG_row_index, var]=avg_var
    df_AVG.to_excel(excel_avg_path,index=False)





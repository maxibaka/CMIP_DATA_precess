# 功能：1.读取2060年的一个GCM
# 2。读取读取2060年的变量

import os
import re
import numpy as np
import pandas as pd

pressure2060_path=r'E:\WRF\CMIP_Data\avg_pressure_2060.xlsx'
pressure2024_path=r'E:\WRF\CMIP_Data\avg_pressure_2024.xlsx'
pressure_difference_path=r'E:\WRF\CMIP_Data\avg_pressure_difference.xlsx'
sheets=['BCC-CSM','CanESM5','GFDL-CM','MPIESM-AMO']
pressure_variables=['zg', 'hus', 'hur', 'ta', 'ua', 'va']
levels=[100000,92500,85000,70000,60000,50000,40000
,30000,25000,20000,15000,10000,7000,5000
,3000,2000,1000,500,100]
# 使用 ExcelWriter 打开目标文件，确保所有 sheet 能正确写入
with pd.ExcelWriter(pressure_difference_path, engine='openpyxl') as writer:
    for sheet in sheets:
        # 读取原始数据
        df2060 = pd.read_excel(pressure2060_path, sheet_name=sheet, engine='openpyxl')
        df2024 = pd.read_excel(pressure2024_path, sheet_name=sheet, engine='openpyxl')
        df_diff = pd.DataFrame(columns=df2060.columns)  # 创建一个空 DataFrame 用于存储差异
        df_diff['level'] = df2060['level']

        for var in pressure_variables:
            for level in levels:
                row_index = df2060[df2060['level'] == level].index[0]
                var_difference = df2060.at[row_index, var] - df2024.at[row_index, var]
                df_diff.at[row_index, var] = var_difference

        # 将差异数据写入对应的 sheet
        df_diff.to_excel(writer, sheet_name=sheet, index=False)

print("All sheets have been successfully written to the file.")








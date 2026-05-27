#功能：先遍历变量，再LEVEL,最后遍历GCMS

import pandas as pd

pressure_difference_path=r'E:\WRF\CMIP_Data\avg_pressure_difference.xlsx'
avg_GCM_pressure=r'E:\WRF\CMIP_Data\avg_GCMs_pressure.xlsx'

df_avg=pd.read_excel(avg_GCM_pressure,engine='openpyxl')

sheets=['BCC-CSM','CanESM5','GFDL-CM','MPIESM-AMO']
pressure_variables=['zg', 'hus', 'hur', 'ta', 'ua', 'va']
levels=[100000,92500,85000,70000,60000,50000,40000
,30000,25000,20000,15000,10000,7000,5000
,3000,2000,1000,500,100]

for var in pressure_variables:
    for level in levels:
        sum_level=0
        for sheet in sheets:
            df = pd.read_excel(pressure_difference_path, sheet_name=sheet, engine='openpyxl')
            row_index= df[df['level']==level].index[0]
            value=df.at[row_index,var]
            sum_level=value+sum_level
        avg_level=sum_level/4

        # 写入对应的格子
        df_avg.at[row_index,var]=avg_level

df_avg.to_excel(avg_GCM_pressure,index=False)


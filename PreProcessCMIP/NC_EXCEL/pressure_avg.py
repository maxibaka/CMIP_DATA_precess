import os
import re
import numpy as np
import pandas as pd
import xarray as xr
from datetime import datetime

from openpyxl import load_workbook


def timenum(start_str,target_str):
    # 定义起止时间
    start_date_str = start_str
    end_date_str = target_str
    # 将字符串转换为datetime对象
    start_date = datetime.strptime(start_date_str, "%Y%m")
    end_date = datetime.strptime(end_date_str, "%Y%m")
    # 计算月份差
    num_months = (end_date.year - start_date.year) * 12 + (end_date.month - start_date.month)
    # print(f"从{start_date_str}到{end_date_str}之间相隔的月份数为: {num_months}")
    return num_months





# 将计算的值存入excel中：
# 读取指定的excel和指定的sheet,GCM
# 数据写入 variable列 时间行

def write_value(sheet_GCM, variable,pre_lev,value):

    pre_lev = np.int64(pre_lev)
    print(f'{pre_lev}pre_lev')
    # 读取指定sheet
    excel_path=r'E:\WRF\CMIP_Data\avg_pressure_2024.xlsx'
    df = pd.read_excel(excel_path, sheet_name=sheet_GCM, engine='openpyxl')
    print(df['level'].dtype)

    # Find the row index where the 'level' column has the value 100000
    row_index = df[df['level'] == pre_lev].index[0]
    print(f'找到行{row_index}')

    # 加载工作簿
    wb = load_workbook(excel_path)
    ws = wb[sheet_GCM]
    # 获取列名为 'tsl' 的列号
    col_idx = None
    for cell in ws[1]:  # 假设第一行为表头
        if cell.value == variable:
            col_idx = cell.column
            print(f'变量{variable}在{col_idx}列')
            break

    ws.cell(row=(row_index+2) , column=col_idx, value=value)
    print(f"成功写入值 {value} 到 行 {row_index}, 列名{col_idx}")

    # 保存工作簿
    wb.save(excel_path)


def calculate_mean(GCM,target_time,var_str,nc_path,start_date,target_date):
    dataset = xr.open_dataset(nc_path)
    # 查看所有变量名（确认目标变量名称）
    # print(dataset.variables.keys())  # 例如：['temperature', 'humidity', 'time', ...]
    # 查看 plev 的所有值
    if 'plev' in dataset.coords:
        print("气压层 (plev) 的所有值:", dataset['plev'].values)
    else:
        raise KeyError("数据集中没有找到 'plev' 维度或坐标！")

    # 选取目标变量（例如温度）
    variable = dataset[var_str]
    # 解析时间坐标（若未自动解析）
    num = timenum(start_date,target_date)
    index_time = dataset.time.isel(time=num)  # 使用isel索引第一个时间点
    # print(index_time)

    for plev_num in dataset['plev'].values:

        print(f'正在处理{plev_num}')
        # 筛选时间段和气压层
        subset = variable.sel(time=index_time, plev=plev_num)

        # # 验证筛选结果的时间范围
        # print(subset.time.min().values, subset.time.max().values)
        # 若需全局平均值（所有维度聚合）
        global_mean = subset.mean()
        mean_value = float(global_mean.values)
        #
        write_value(GCM,var_str,plev_num,mean_value)
        #
        # # 输出结果
        # # print(f"时间平均温度：{mean_temp.values}")
        print(f"plev{plev_num}全局平均：{mean_value}")




# 批量处理文件，
# 先筛选出平面的数据
# 文件名带有mon字样的，只处理频率为 月 的数据
# 处理文件名，拿到变量名和 起始时间
# 读取.nc文件
input_dir='E:\WRF\CMIP_Data\Download'
GCM='CanESM5'#GFDL-CM   BCC-CSM   MPIESM-AMO   CanESM5
input_dir=fr'{input_dir}\{GCM}'
#检查是不是3D数据
single_var=['zg','hus','hur','ta','ua','va']
single_files=[]
freq_target= 'mon'
time_target_str='202408'
time_target= datetime.strptime(time_target_str, "%Y%m")

for filename in os.listdir(input_dir):
    variable=filename.split('_')[0]
    freq=filename.split('_')[1]
    print(filename)
    print(freq)
    print(variable)
    # 判断是不是   2D数据   和频率是不是 月
    if variable in single_var and freq_target in freq :

        period = filename.split('_')[-1]
        start_period_str = period.split('-')[0]
        end_period_str = period.split('-')[1].split('.')[0]
        start_period = datetime.strptime(start_period_str, "%Y%m")
        end_period = datetime.strptime(end_period_str, "%Y%m")
        if time_target>start_period and time_target<end_period:
            print('文件包含目标时间,进行平均值计算')
            print(period)
            print(start_period_str)
            print(end_period_str)
            nc_path=os.path.join(input_dir,filename)

            calculate_mean(GCM,time_target_str,variable,nc_path,start_period_str,time_target_str) #(GCM,target_time,var_str,nc_path,start_date,target_date)
        else:
            print('文件不包含目标时间段')






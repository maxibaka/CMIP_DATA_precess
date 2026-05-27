import xarray as xr
import pandas as pd
from datetime import timedelta
import os

def interpolate_to_3hourly(file_path, output_file_path):
    # 打开NetCDF文件，使用dask进行懒加载
    ds = xr.open_dataset(file_path, chunks={})

    # 获取原始时间轴
    time_original = ds['time'].values
    print(time_original)

    # 确定原始时间轴的起始时间和结束时间
    start_time = pd.to_datetime(time_original[0])
    print(start_time)
    end_time = pd.to_datetime(time_original[-1]) + timedelta(hours=6)  # 包含最后一个时间点后的6小时以确保完整覆盖
    print(end_time)

    # 创建新的时间轴（每3小时）
    new_time = pd.date_range(start=start_time, end=end_time, freq='3h')
    print(new_time)

    # 插值到新的时间轴上
    ds_interpolated = ds.interp(time=new_time)

    # 如果需要调整时间轴以确保包含每天的00:00时刻
    if new_time[-1].hour != 0:
        next_day_start = new_time[-1] + timedelta(hours=(24 - new_time[-1].hour))
        final_new_time = pd.date_range(start=start_time, end=next_day_start, freq='3h')
        ds_interpolated = ds_interpolated.interp(time=final_new_time)

    # 保存为新的NetCDF文件
    ds_interpolated.to_netcdf(output_file_path)

input_dir = 'E:\WRF\CMIP_Data\Step1_Subtime'
output_dir ="E:\WRF\CMIP_Data\Step2_Interpolate"
i=0
for filename in os.listdir(input_dir):
    if filename.endswith('.nc'):
        # 构建完整的文件路径
        file_path = os.path.join(input_dir, filename)
        # 拆分文件名和时间戳
        name_part, time_part = filename.rsplit('_', 1)
        # 提取小时部分
        start_hours = time_part[8:10]
        if start_hours == "03":
            # 根据提取的时间书写
            AfterSubName = f"{name_part}3hourly.nc"
            AfterSub_path = os.path.join(output_dir, AfterSubName)
            interpolate_to_3hourly(file_path, AfterSub_path)
            i=i+1
            print(i)




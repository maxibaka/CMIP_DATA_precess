import xarray as xr
import os
import dask.array as da
import re


# 定义输入和输出目录
input_dir = 'E:\WRF\CMIP_Data\Download\ssp585'
output_dir = 'E:\WRF\CMIP_Data\Step1_Subtime\ssp585'

# 定义函数来处理单个文件
def extract_and_save_data(file_path, output_file_path):
    # 打开NetCDF文件
    ds = xr.open_dataset(file_path, chunks={})

    # 选择2035年的数据
    ds_2035 = ds.sel(time=slice('2035-07-30', '2035-08-30'))

    # 保存为新的NetCDF文件
    ds_2035.to_netcdf(output_file_path)
    print("_____")

    # 关闭文件（可选，因为xarray会自动管理）
    ds.close()

# 批量处理，要处理的文件路径和输出路径
for filename in os.listdir(input_dir):
    if filename.endswith('.nc'):
        # 构建完整的文件路径
        file_path = os.path.join(input_dir, filename)
        # 拆分文件名和时间戳
        name_part, time_part = filename.rsplit('_', 1)
        starttime , endtime = time_part.rsplit('-', 1)
        # 提取小时部分
        star_hours = starttime[8:10]
        end_hours = endtime[8:10]
        # 根据提取的时间书写
        AfterSubName = f"{name_part}_20350730{star_hours}00-20350830{end_hours}00.nc"
        AfterSub_path = os.path.join(output_dir, AfterSubName)

        # 调用函数处理文件
        extract_and_save_data(file_path, AfterSub_path)






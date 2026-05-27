import os
import re

input_dir='E:\WRF\cmip6-to-wrfinterm-master\sample\MPI-ESM1-2-HR'
for filename in os.listdir(input_dir):
    if filename.endswith('.nc'):
        # 构建完整的文件路径
        file_path = os.path.join(input_dir, filename)
        old_path = file_path
        # 拆分文件名和时间戳
        name_part, time_part = filename.rsplit('_', 1)
        startHour=time_part[0:10]
        Judge_10=time_part[10:11]
        if Judge_10=='-':
            endHour = time_part[11:21]
        else:
            endHour = time_part[10:20]
        new_filename = f'{name_part}_{startHour}00-{endHour}00.nc'
        new_path = os.path.join(input_dir , new_filename)
        os.rename(old_path,new_path)
        print(new_filename)




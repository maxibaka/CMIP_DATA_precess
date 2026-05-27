#!/usr/bin/env python
""" 
Python script to download selected files from rda.ucar.edu.
After you save the file, don't forget to make it executable
i.e. - "chmod 755 <name_of_script>"
"""
import sys, os
from urllib.request import build_opener
from datetime import datetime, timedelta

opener = build_opener()
# 定义下载位置，请根据需要修改路径


scenrioNub=8.5
noPoint=int(scenrioNub*10)
download_dir = f"E:\WRF\cesm\RCP{noPoint}"
BASE_URL = f'https://data.rda.ucar.edu/d316001/RCP{scenrioNub}/2100/CCSM4_CMIP5_MOAR_BC_RCP{noPoint}:'
# 定义时间范围
# 构建完整的url
# 每6小时加一次
starttime='2100-08-01_00'
endtime='2100-08-30_00'
# 将字符串转换为datetime对象
start = datetime.strptime(starttime, '%Y-%m-%d_%H')
end = datetime.strptime(endtime, '%Y-%m-%d_%H')
# 设置增量（6小时）
delta = timedelta(hours=6)
# 遍历并打印每个时间点
current = start
while current <= end:
    timestr=current.strftime('%Y-%m-%d_%H')

    file=f'{BASE_URL}{timestr}'
    print(file)
    ofile = os.path.basename(file).replace(':', '_')
    sys.stdout.write("downloading " + ofile + " ... ")
    sys.stdout.flush()

    # 确保下载目录存在
    os.makedirs(download_dir, exist_ok=True)

    infile = opener.open(file)
      # 构建完整的输出文件路径
    outfile_path = os.path.join(download_dir, ofile)
    
    with open(outfile_path, "wb") as outfile:
      outfile.write(infile.read())

    sys.stdout.write("done\n")
    current += delta
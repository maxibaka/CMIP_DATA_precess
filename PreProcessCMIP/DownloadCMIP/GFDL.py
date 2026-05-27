
import os
import winsound
import requests
import time
#下载CMIP6的数据


# 响声
def play_sound():
    # 播放系统提示音
    winsound.Beep(500, 1000)  # 频率 1000 Hz，持续时间 500 毫秒

# 转换显示的单位
def format_size(size_bytes):
    """将字节数转换为更易读的单位（KB、MB、GB）"""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.2f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"


# 检查文件在服务器是否存在
def check_exist(files, URLs):
    session = requests.Session()
    # I是序号
    i=0
    num=len(files)
    for i in range(0,num):
        filename=files[i]
        url=URLs[i]
        # 发送HEAD请求检查文件是否存在
        response = session.head(url,allow_redirects=True)
        if response.status_code == 200:
            # 文件的大小
            size_bytes = int(response.headers.get('Content-Length', 0))
            size_formatted = format_size(size_bytes)
            print(f"[{i}].File {filename} exists")
            print(f"大小：{size_formatted }")
        else:
            print(f"File {filename} does not exist on the server. Status code: {response.status_code}")

def Download_Data(nums):
    for n in nums:
        url = files_url[n]
        filename = files[n]
        filepath = os.path.join(DOWNLOAD_DIR, filename)
        print(f"Downloading {filename} to {filepath}...")

        start_time = time.time()
        downloaded_size = 0

        # 发送请求
        response = requests.get(url, stream=True)
        if response.status_code == 200:
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:  # 过滤掉空的chunk
                        f.write(chunk)
                        downloaded_size += len(chunk)
                        elapsed_time = time.time() - start_time
                        if elapsed_time > 0:
                            speed = downloaded_size / elapsed_time / 1024  # 转换为KB/s
                            print(
                                f"\rDownloading {filename}: {downloaded_size / 1024 / 1024:.2f} MB downloaded, Speed: {speed:.2f} KB/s",
                                end="")
            print(f"\nDownloaded {filename} to {filepath}")
            play_sound()
        else:
            print(f"Failed to download {filename}. Status code: {response.status_code}")


# 定义日期范围
STRTDATE = "205501"
ENDDATE = "209412"
scenrio = "ssp245"
sourceID='BCC-CSM2-MR'
label='r1i1p1f1'
freq = "Amon"
version='v20190314'
# sourceID = "MPI-ESM1-2-HR"
# 定义基础URL
#               https://esgf-data1.llnl.gov/thredds/dodsC/css03_data/CMIP6/ScenarioMIP/NCAR/CESM2/ssp245/r11i1p1f1/Amon/tas/gn/v20200528/tas_Amon_CESM2_ssp245_r11i1p1f1_gn_201501-206412.nc
# https://esgf-data1.llnl.gov/thredds/fileServer/css03_data/CMIP6/ScenarioMIP/MPI-M/MPI-ESM1-2-LR/ssp245/r2i1p1f1/Amon/hur/gn/v20190710/hur_Amon_MPI-ESM1-2-LR_ssp245_r2i1p1f1_gn_201501-203412.nc
# https://aims3.llnl.gov/thredds/fileServer/css03_data/CMIP6/ScenarioMIP/BCC/BCC-CSM2-MR/ssp245/r1i1p1f1/Amon/hur/gn/v20190314/hur_Amon_BCC-CSM2-MR_ssp245_r1i1p1f1_gn_201501-205412.nc
BASE_URL = fr"https://aims3.llnl.gov/thredds/fileServer/css03_data/CMIP6/ScenarioMIP/BCC/"
#

# variables=['hus','ta','ua','va','zg','ts','ps','psl','tas','huss','uas','vas','mrsol','mrsos','tsl']
variables=['uas','vas','tas','psl','ts','mrsos','mrsol','tsl',
           'hus','ta','va','ua','zg','hur']
files=[]
files_url=[]
for variable in variables:
    file_name = fr'{variable}_{freq}_{sourceID}_{scenrio}_{label}_gn_{STRTDATE}-{ENDDATE}.nc'
    file_url=fr'{BASE_URL}{sourceID}/{scenrio}/{label}/{freq}/{variable}/gn/{version}/{file_name}'
    files.append(file_name)
    files_url.append(file_url)


for file_url in files_url:
    print(file_url)

# 过多久后开始下载
# time.sleep(60)
check_exist(files,files_url)
# 自定义下载路径
DOWNLOAD_DIR = f"E:\WRF\CMIP_Data\Download\BCC-CSM"

# 确保下载目录存在
# if not os.path.exists(DOWNLOAD_DIR):
#     os.makedirs(DOWNLOAD_DIR)

# 大小小于20G的变量文件
Order_n=[8,9,10,11,12,13]
# # Order_n=[12]
# # 大小大于20G的变量文件,9号一般检索不到，huss
# # Order_n=[0,1,4]
# # # 下载文件
Download_Data(Order_n)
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
def check_exist(files,BASE_URL):
    session = requests.Session()
    i=0
    for file in files:

        #文件的网址
        url = f"{BASE_URL}/{file.format(scenrioNub=scenrioNub, STRTDATE=STRTDATE, ENDDATE=ENDDATE)}"
        #文件名
        filename = url.split("/")[-1]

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
        i = i + 1
def Download_Data(nums):
    for n in nums:
        url = f"{BASE_URL}/{files[n].format(scenrioNub=scenrioNub, STRTDATE=STRTDATE, ENDDATE=ENDDATE)}"
        filename = url.split("/")[-1]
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
            # play_sound()
        else:
            print(f"Failed to download {filename}. Status code: {response.status_code}")


# 定义日期范围
STRTDATE = "203501010600"
ENDDATE = "204001010000"
scenrioNub = "370"

# 定义基础URL
BASE_URL = f"http://esgf3.dkrz.de/thredds/fileServer/cmip6/ScenarioMIP/DKRZ/MPI-ESM1-2-HR/ssp{scenrioNub}/r1i1p1f1"
#

# 定义要下载的文件列表
files = [
    "6hrPlevPt/hus/gn/v20190710/hus_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/ta/gn/v20190710/ta_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/ua/gn/v20190710/ua_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/va/gn/v20190710/va_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/zg/gn/v20190710/zg_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/ts/gn/v20190710/ts_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrLev/ps/gn/v20190710/ps_6hrLev_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/psl/gn/v20190710/psl_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/tas/gn/v20190710/tas_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/huss/gn/v20190710/huss_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/uas/gn/v20190710/uas_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/vas/gn/v20190710/vas_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/mrsol/gn/v20190710/mrsol_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/mrsos/gn/v20190710/mrsos_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc",
    "6hrPlevPt/tsl/gn/v20190710/tsl_6hrPlevPt_MPI-ESM1-2-HR_ssp{scenrioNub}_r1i1p1f1_gn_{STRTDATE}-{ENDDATE}.nc"
]
# 过多久后开始下载
# time.sleep(60)
check_exist(files,BASE_URL)
# 自定义下载路径
DOWNLOAD_DIR = f"E:\WRF\CMIP_Data\Download\ssp{scenrioNub}"

# 确保下载目录存在
if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

# 大小小于20G的变量文件
# Order_n=[2,3,5,6,7,8,10,11,12,13,14]
Order_n=[12]
# 大小大于20G的变量文件,9号一般检索不到，huss
# Order_n=[0,1,4]
# # 下载文件
# Download_Data(Order_n)
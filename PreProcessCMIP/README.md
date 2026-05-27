# PreProcessCMIP - CMIP6 气候模式数据预处理系统

这是一个用于下载和预处理 CMIP6（耦合模式比较计划第 6 阶段）气候模式数据的 Python 工具包，主要为 WRF 模式提供边界条件数据。

## 项目结构

```
PreProcessCMIP/
├── DownloadCMIP/       # 数据下载模块
├── PreProcess/         # 数据预处理模块
├── NC_EXCEL/           # 数据分析与导出模块
└── README.md
```

## 功能模块

### 1. DownloadCMIP - 数据下载

从 ESGF (Earth System Grid Federation) 数据服务器下载多个全球气候模式的数据。

**支持的气候模式：**
- BCC-CSM
- CESM2
- GFDL
- MPI-ESM-AMO

**下载的气象变量：**
- 气压层变量：hus(比湿), ta(气温), ua(纬向风), va(经向风), zg(位势高度)
- 地表变量：ts(海表温度), ps(地表气压), psl(海平面气压), tas(近地表气温), huss(近地表比湿), uas(近地表纬向风), vas(近地表经向风), mrsol(土壤湿度), mrsos(表层土壤湿度), tsl(土壤温度)

**主要脚本：**
- `DownloadData.py` - 通用下载脚本
- `BCC-CSM.py` - BCC-CSM 模式下载
- `CESM_download.py` / `Download_CESM2.py` - CESM 模式下载
- `GFDL.py` - GFDL 模式下载
- `MPI-ESM-AMO.py` - MPI-ESM-AMO 模式下载

### 2. PreProcess - 数据预处理

对下载的 NetCDF 数据进行预处理。

**主要脚本：**
- `Step1_SubTime.py` - 时间切片：提取指定时间段的数据
- `Step2_Interpolate.py` - 时间插值：将 6 小时频率数据插值到 3 小时
- `Rename.py` - 文件重命名
- `Rename_CESM.py` - CESM 数据重命名

### 3. NC_EXCEL - 数据分析与导出

处理 NetCDF 数据并计算统计量，导出到 Excel 表格。

**主要脚本：**
- `single_avg.py` - 单一变量平均值计算
- `avg_single_4GCMs.py` - 4个 GCM 模式的单一变量平均
- `pressure_avg.py` - 气压层平均值计算
- `avg_pressure_4GCM.py` - 4个 GCM 模式的气压层平均
- `pressure_difference.py` - 气压层差值计算

## 工作流程

1. **数据下载** - 从 ESGF 服务器下载 CMIP6 模式数据
2. **时间切片** - 提取目标时间段（如 2035年7-8月）
3. **时间插值** - 将 6 小时数据插值到 3 小时频率
4. **统计分析** - 计算各变量的平均值
5. **结果导出** - 将结果保存到 Excel 表格

## 依赖库

- `xarray` - 处理 NetCDF 数据
- `numpy` - 数值计算
- `pandas` - 数据分析
- `openpyxl` - Excel 文件读写
- `requests` - HTTP 请求
- `dask` - 并行计算

## 使用说明

### 数据下载

修改 `DownloadCMIP/` 目录下对应脚本的路径和参数，然后运行：

```python
python DownloadData.py
```

### 数据预处理

1. 修改 `PreProcess/Step1_SubTime.py` 中的输入输出路径和目标时间段
2. 运行时间切片：`python Step1_SubTime.py`
3. 修改 `PreProcess/Step2_Interpolate.py` 中的路径
4. 运行时间插值：`python Step2_Interpolate.py`

### 数据分析

修改 `NC_EXCEL/` 目录下对应脚本的参数，然后运行：

```python
python single_avg.py
```

## 注意事项

- 所有路径需要根据实际环境进行修改
- 下载的数据较大，确保有足够的磁盘空间
- 建议使用虚拟环境管理依赖

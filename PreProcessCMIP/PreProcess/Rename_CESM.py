import os
import re

def rename_files_in_directory(directory):
    # 定义正则表达式模式，匹配文件名中的日期部分
    date_pattern = re.compile(r'(\d{4}-\d{2}-\d{2}_\d{2})')

    # 遍历指定目录下的所有文件
    for filename in os.listdir(directory):
        # 使用正则表达式查找文件名中的日期部分
        match = date_pattern.search(filename)

        if match:
            # 构造新的文件名，只包含日期部分
            filename_time = match.group(1)
            new_filename=f'CCSM#{filename_time}'
            # print(new_filename)
            # 获取文件的完整路径
            old_file_path = os.path.join(directory, filename)

            new_file_path = os.path.join(directory, new_filename)
            # 重命名文件
            os.rename(old_file_path, new_file_path)


# 指定要处理的目录
directory_to_process = 'E:\WRF\cesm\RCP85'

# 调用函数处理目录下的文件
rename_files_in_directory(directory_to_process)
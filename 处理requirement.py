def process_text_file(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f_in:
        with open(output_file, 'w', encoding='utf-8') as f_out:
            for line in f_in:
                line = line.strip()  # 去除行尾的空白字符
                if '@' in line:
                    line = line.split('@')[0]  # 以@符号为分隔符，保留分隔符前面的内容
                f_out.write(line + '\n')  # 写入处理后的行到输出文件

# 输入文件路径和输出文件路径
input_file_path = 'requirement.txt'
output_file_path = 'requirement1.txt'

# 处理文本文件
process_text_file(input_file_path, output_file_path)

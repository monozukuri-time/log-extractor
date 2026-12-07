#用途　エラー抽出
def extract_errors(input_file, output_file):
    error_count = 0
    with open(input_file, "r", encoding="utf-8") as f_in:
        with open(output_file, "w", encoding="utf-8") as f_out: 
            for line in f_in: 
                if "ERROR" in line: 
                    f_out.write(line) 
                    error_count += 1
    print(f"抽出完了：エラーは {error_count} 件でした。") 

extract_errors("server.log", "error_report.txt") 
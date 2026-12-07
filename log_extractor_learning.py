#自己学習用
#各処理理解の役割理解、Pythonの構文理解のため説明コメントをつけています。
def extract_errors(input_file, output_file): #def＝自分の関数　input_file,output_fileは引数　:関数の中身の始まり
    error_count = 0 #最初は0
    with open(input_file, "r", encoding="utf-8") as f_in: #with=処理終了時ファイルを自動的に閉じる　"r"=読み取り　encoding="utf-8"＝文字の読み込み方式を指定　open()=ファイルを開く as f_in=開いたファイルにf_inと名付ける
        with open(output_file, "w", encoding="utf-8") as f_out: #"w"書き込み
            for line in f_in: #for=繰り返し in=どこから取り出すのか指定
                if "ERROR" in line: #if=もし
                    f_out.write(line) #.write()ファイルに書き込む
                    error_count += 1
    print(f"抽出完了：エラーは {error_count} 件でした。") #print()=文字を表示 f=文字列の中に変数を埋め込めるようにする {error_count}=変数の中身を表示

extract_errors("server.log", "error_report.txt") #引数に渡す情報の指定

'''
ブラウザのブックマークHTMLファイルをRaycastのQuicklink JSON形式に変換するスクリプト
src/bookmarks*.html を読み込み、dest/raycast_quicklinks.json に出力します。
'''

from html.parser import HTMLParser
import json
import glob
import os

class BookmarkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.quicklinks = []
        
    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        
        if tag == 'a':
            url = attrs_dict.get('href', '')
            self.current_link = url
            
    def handle_data(self, data):
        data = data.strip()
        if hasattr(self, 'current_link') and data:
            # タイトルの後ろにURLを追加
            name_with_url = f"{data} {self.current_link}"
            
            self.quicklinks.append({
                "name": name_with_url,
                "link": self.current_link,
                "application": "com.google.Chrome"
            })
            delattr(self, 'current_link')

def convert_bookmarks_to_quicklinks(src_dir='src', dest_dir='dest', output_filename='raycast_quicklinks.json'):
    # srcディレクトリ内のbookmarks*.htmlを検索
    pattern = os.path.join(src_dir, 'bookmarks*.html')
    html_files = glob.glob(pattern)
    
    if not html_files:
        print(f"❌ {src_dir}/ 内にパターン 'bookmarks*.html' に一致するファイルが見つかりません")
        return
    
    print(f"📂 {len(html_files)} 件のファイルを処理します:")
    for f in html_files:
        print(f"  - {f}")
    
    all_quicklinks = []
    
    for html_file in html_files:
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        parser = BookmarkParser()
        parser.feed(html_content)
        all_quicklinks.extend(parser.quicklinks)
        print(f"  ✓ {html_file}: {len(parser.quicklinks)} 件")
    
    # destディレクトリを作成（存在しない場合）
    os.makedirs(dest_dir, exist_ok=True)
    
    # JSON出力
    output_path = os.path.join(dest_dir, output_filename)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(all_quicklinks, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ 合計 {len(all_quicklinks)} 件のブックマークを変換しました")
    print(f"📁 出力先: {output_path}")

# 実行
convert_bookmarks_to_quicklinks()
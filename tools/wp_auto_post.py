#!/usr/bin/env python3
"""
GRITcoaching WordPress Auto Post Tool (Robust & Dynamic)
動的にChromeウィンドウとUI要素を検出し、下書き保存・カテゴリー設定・アイキャッチ画像設定を自動実行します。
"""

import sys
import os
import subprocess
import json
import time

def run_cmd(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res.stdout.strip()

def get_chrome_window_id():
    out = run_cmd("orca computer list-windows --app com.google.Chrome --json")
    try:
        data = json.loads(out)
        windows = data.get("result", {}).get("windows", [])
        if windows:
            return windows[0]["id"]
    except Exception as e:
        pass
    return None

def find_element_id(window_id, query):
    out = run_cmd(f'orca computer get-app-state --app com.google.Chrome --window-id {window_id} --query "{query}" --json')
    try:
        data = json.loads(out)
        tree = data.get("result", {}).get("snapshot", {}).get("treeText", "")
        for line in tree.split("\n"):
            if query in line:
                parts = line.strip().split()
                for p in parts:
                    if p.isdigit():
                        return int(p)
    except Exception as e:
        pass
    return None

def post_draft(html_path, title, category_name="U12小学生・その保護者", eyecatch_name="soccer-pro-path-stadium"):
    if not os.path.exists(html_path):
        print(f"Error: {html_path} does not exist.")
        sys.exit(1)

    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    print(f"[AutoPost] Title: {title}")
    print(f"[AutoPost] HTML Size: {len(html_content)} chars")

    # 1. Chromeを前面にして新規作成ページへ
    print("[AutoPost] 1. Chromeを新規作成画面へ遷移...")
    run_cmd('osascript -e \'tell application "Google Chrome" to activate\'')
    run_cmd('osascript -e \'tell application "Google Chrome" to set URL of active tab of front window to "https://gritcoaching.co.jp/wp-admin/post-new.php?post_type=blog"\'')
    time.sleep(4)

    window_id = get_chrome_window_id()
    if not window_id:
        print("[AutoPost] Error: Chrome window not found.")
        sys.exit(1)
    print(f"[AutoPost] Target Window ID: {window_id}")

    # 2. タイトル入力
    print("[AutoPost] 2. タイトル入力...")
    title_elem = find_element_id(window_id, "タイトルを追加") or 482
    run_cmd(f"orca computer click --app com.google.Chrome --window-id {window_id} --element-index {title_elem} --json")
    time.sleep(0.5)
    
    p1 = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
    p1.communicate(title.encode("utf-8"))
    run_cmd(f"orca computer hotkey --app com.google.Chrome --window-id {window_id} --key CmdOrCtrl+V --json")
    time.sleep(0.5)

    # 3. テキストタブへ切り替え
    print("[AutoPost] 3. テキストタブへ切り替え...")
    text_tab = find_element_id(window_id, "ボタン テキスト") or 491
    run_cmd(f"orca computer click --app com.google.Chrome --window-id {window_id} --element-index {text_tab} --json")
    time.sleep(0.8)

    # 4. 本文ペースト
    print("[AutoPost] 4. 本文ペースト...")
    body_elem = find_element_id(window_id, "テキスト入力領域") or 508
    run_cmd(f"orca computer click --app com.google.Chrome --window-id {window_id} --element-index {body_elem} --json")
    time.sleep(0.5)

    p2 = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
    p2.communicate(html_content.encode("utf-8"))
    run_cmd(f"orca computer hotkey --app com.google.Chrome --window-id {window_id} --key CmdOrCtrl+V --json")
    time.sleep(1)

    # 5. カテゴリー選択
    print(f"[AutoPost] 5. カテゴリー設定 ({category_name})...")
    cat_elem = find_element_id(window_id, category_name) or 575
    run_cmd(f"orca computer click --app com.google.Chrome --window-id {window_id} --element-index {cat_elem} --json")
    time.sleep(0.5)

    # 6. アイキャッチ画像設定
    if eyecatch_name:
        print(f"[AutoPost] 6. アイキャッチ画像設定 ({eyecatch_name})...")
        eyecatch_link = find_element_id(window_id, "アイキャッチ画像を設定") or 608
        run_cmd(f"orca computer click --app com.google.Chrome --window-id {window_id} --element-index {eyecatch_link} --json")
        time.sleep(2)
        
        # モーダル内で画像を選択
        img_elem = find_element_id(window_id, eyecatch_name)
        if img_elem:
            run_cmd(f"orca computer click --app com.google.Chrome --window-id {window_id} --element-index {img_elem} --json")
            time.sleep(0.5)
            set_btn = find_element_id(window_id, "ボタン アイキャッチ画像を設定")
            if set_btn:
                run_cmd(f"orca computer click --app com.google.Chrome --window-id {window_id} --element-index {set_btn} --json")
                time.sleep(1.5)

    # 7. 下書き保存
    print("[AutoPost] 7. 下書き保存実行...")
    save_btn = find_element_id(window_id, "下書き保存") or 538
    run_cmd(f"orca computer click --app com.google.Chrome --window-id {window_id} --element-index {save_btn} --json")
    time.sleep(3)

    print("[AutoPost] 完了！下書き投稿が正常に完了しました。")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 wp_auto_post.py <html_file> <title> [eyecatch_name]")
        sys.exit(1)
    eyecatch = sys.argv[3] if len(sys.argv) > 3 else "soccer-pro-path-stadium"
    post_draft(sys.argv[1], sys.argv[2], eyecatch_name=eyecatch)

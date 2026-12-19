#!/usr/bin/env python3
"""リライト案を WordPress に反映する（承認後に使う）。何も付けずに実行すると確認だけ（dry-run）。

  python3 apply.py              # 確認のみ: 公開中の記事が snapshot 取得後に変わっていないか・差分の量を表示
  python3 apply.py --apply 2323 # 2323 だけ反映（2286 / all も可）

反映内容:
  - 本文（drafts/<id>-content.html。__DATE_MODIFIED__ は実行日に置換）と、記事タイトル（meta.json の post_title）
    → POST /wp-json/wp/v2/blog/<id>
  - AIOSEO のタイトル・説明文だけ → POST /wp-json/aioseo/v1/posts-list/update-details-column
    （/aioseo/v1/post の全体保存はデータを壊した前例があるので使わない）
反映前に、その時点の本文と AIOSEO の値を backups/ に保存する。
公開中の記事が snapshot 取得後に更新されていたら止まる（他の人の編集を上書きしないため）。
認証情報は ~/claude/auto-writing-gritcoaching/.env（WP_URL / WP_USERNAME / WP_APP_PASSWORD）。
"""
import base64
import datetime
import json
import pathlib
import sys
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ENV = pathlib.Path.home() / "claude/auto-writing-gritcoaching/.env"
META = json.loads((HERE / "meta.json").read_text())

env = {}
for line in ENV.read_text().splitlines():
    if "=" in line:
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip("\"'")
BASE = env["WP_URL"].rstrip("/")
AUTH = "Basic " + base64.b64encode(f"{env['WP_USERNAME']}:{env['WP_APP_PASSWORD']}".encode()).decode()


def call(path, method="GET", data=None):
    req = urllib.request.Request(
        BASE + path, method=method,
        headers={"Authorization": AUTH, "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
        data=json.dumps(data).encode() if data is not None else None)
    try:
        body = urllib.request.urlopen(req).read().decode()
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} {path}: {e.read().decode()[:300]}")
    starts = [i for i in (body.find("{"), body.find("[")) if i >= 0]  # PHP の警告が前に付くことがある
    return json.loads(body[min(starts):] if starts else body)


def aioseo(pid):
    return call(f"/wp-json/aioseo/v1/post?postId={pid}")["data"]["currentPost"]


def check(pid):
    snap = json.loads((HERE / f"snapshot/{pid}-meta.json").read_text())
    live = call(f"/wp-json/wp/v2/blog/{pid}?context=edit")
    same = live["modified"] == snap["modified"] and live["content"]["raw"] == (HERE / f"snapshot/{pid}-content.html").read_text()
    draft = (HERE / f"drafts/{pid}-content.html").read_text()
    print(f"[{pid}] {live['link']}")
    print(f"  公開中の更新日時 {live['modified']} / snapshot {snap['modified']} → {'変化なし' if same else '★snapshot 後に更新あり（build_drafts.py を最新本文でやり直すこと）'}")
    print(f"  本文 {len(live['content']['raw'])} → {len(draft)} 文字")
    print(f"  記事タイトル: {live['title']['raw']} → {META[pid]['post_title']}")
    a = aioseo(pid)
    print(f"  AIOSEO title: {a.get('title')} → {META[pid]['aioseo_title']}")
    print(f"  AIOSEO desc : {a.get('description')}\n             → {META[pid]['aioseo_description']}")
    return same, live, a


def apply(pid):
    same, live, a = check(pid)
    if not same:
        raise SystemExit("止めました: snapshot 後に記事が更新されています")
    today = datetime.date.today().isoformat()
    bdir = HERE / "backups"
    bdir.mkdir(exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    (bdir / f"{pid}-{stamp}-content.html").write_text(live["content"]["raw"])
    (bdir / f"{pid}-{stamp}-meta.json").write_text(json.dumps(
        {"title": live["title"]["raw"], "aioseo_title": a.get("title"), "aioseo_description": a.get("description")},
        ensure_ascii=False, indent=1))
    content = (HERE / f"drafts/{pid}-content.html").read_text().replace("__DATE_MODIFIED__", today)
    call(f"/wp-json/wp/v2/blog/{pid}", "POST", {"content": content, "title": META[pid]["post_title"]})
    call("/wp-json/aioseo/v1/posts-list/update-details-column", "POST",
         {"postId": int(pid), "title": META[pid]["aioseo_title"], "description": META[pid]["aioseo_description"]})
    # 確認
    after = call(f"/wp-json/wp/v2/blog/{pid}?context=edit")
    a2 = aioseo(pid)
    ok = (after["content"]["raw"] == content and a2.get("title") == META[pid]["aioseo_title"]
          and a2.get("description") == META[pid]["aioseo_description"])
    print(f"  反映 {'OK' if ok else '★不一致あり（backups/ から戻せます）'}  バックアップ: backups/{pid}-{stamp}-*")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--apply"] and len(args) == 2:
        for pid in (["2323", "2286"] if args[1] == "all" else [args[1]]):
            apply(pid)
    elif not args:
        for pid in ("2323", "2286"):
            check(pid)
        print("\n(dry-run です。反映は --apply <id|all>)")
    else:
        raise SystemExit(__doc__)

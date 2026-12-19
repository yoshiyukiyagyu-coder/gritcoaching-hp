"""narration/NN_*.txt → narration/NN_*.mp3 を ElevenLabs で生成（Kozy・stability 0.5・similarity 0.75）。
キーは環境変数 ELEVENLABS_API_KEY か ~/.elevenlabs_key。既存の mp3 は作り直さない（--force で上書き）。"""
import json, os, pathlib, sys, urllib.request
KEY = os.environ.get('ELEVENLABS_API_KEY') or pathlib.Path('~/.elevenlabs_key').expanduser().read_text().strip()
D = pathlib.Path(__file__).parent / 'narration'
# 読み間違えやすい語は、読み上げ用テキストだけ読みに置き換える（画面の表記は変えない）
READ = {'GRIT coaching': 'グリット コーチング', '河岸 貴': 'かわぎし たかし', '河岸さん': 'かわぎしさん',
        '田中碧': 'たなかあお', 'BoS': 'ビーオーエス', '11人': 'じゅういちにん'}
def api(path, body=None):
    req = urllib.request.Request('https://api.elevenlabs.io' + path, method='POST' if body else 'GET',
        data=json.dumps(body).encode() if body else None,
        headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
    return urllib.request.urlopen(req, timeout=120).read()
voices = json.loads(api('/v1/voices'))['voices']
voice = next((v for v in voices if v['name'].lower().startswith('kozy')), None)
if not voice: sys.exit('Kozy がアカウントの声一覧にありません: ' + ', '.join(v['name'] for v in voices))
model = os.environ.get('EL_MODEL', 'eleven_v3')
txts = sorted(D.glob('*.txt')); texts = []
for t in txts:
    s = t.read_text().strip()
    for a, b in READ.items(): s = s.replace(a, b)
    texts.append(s)
for i, t in enumerate(txts):
    out = t.with_suffix('.mp3')
    if out.exists() and '--force' not in sys.argv: continue
    body = {'text': texts[i], 'model_id': model, 'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}}
    if model != 'eleven_v3':  # v3 は前後文脈パラメータ非対応
        body |= {'previous_text': texts[i-1] if i else None, 'next_text': texts[i+1] if i+1 < len(texts) else None}
    out.write_bytes(api(f"/v1/text-to-speech/{voice['voice_id']}?output_format=mp3_44100_192", body))
    print(out.name, 'ok')
print('voice:', voice['name'], '/ model:', model)

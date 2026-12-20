#!/usr/bin/env python3
"""Nhúng video YouTube vào trang từng kỳ còn thiếu + cập nhật danh sách phát (trang chuyên đề, trang /series/).
Nguồn: SCRIPT_GUIDE/production/state.json (youtube: kỳ → link) và youtube/kyNN_meta.json (tiêu đề).
python3 update_videos.py"""
import json, re, glob, html, os
SG = '/Volumes/Videos/claude-workspace/SCRIPT_GUIDE'
os.chdir(os.path.dirname(os.path.abspath(__file__)))
YT = {int(k): v.rsplit('/', 1)[-1] for k, v in json.load(open(f'{SG}/production/state.json'))['youtube'].items()}
PL = {1: 'PLeACRAyXYAaY', 8: 'PLRCzT2iLbkfk', 9: 'PLAqlg2WxTHQI', 10: 'PLGvPgpCgQL6c'}
NAMES = {8: 'Khoa Học &amp; Công Nghệ', 9: 'Cẩm Nang Tâm Thức Vũ Trụ', 10: 'Lịch Sử Bị Che Giấu &amp; Nền Văn Minh Cổ Đại'}
ALLOW = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share'
def title(k):
    return html.escape(json.load(open(f'{SG}/youtube/ky{k:02d}_meta.json'))['title'], quote=True)
added = []
for k in range(72, 101):
    s = (k - 1) // 10 + 1
    if k not in YT or s not in PL: continue
    f = glob.glob(f'series/s{s}/{k:02d}-*/index.html')[0]
    t = open(f, encoding='utf-8').read()
    if 'class="video-embed"' in t: continue
    v, pl = YT[k], PL[s]
    sec = (f'  <section class="video-embed">\n    <p class="video-embed-label">▶ Xem video kỳ này</p>\n'
           f'    <div class="video-frame"><iframe src="https://www.youtube-nocookie.com/embed/{v}?list={pl}&amp;rel=0" title="{title(k)}" loading="lazy" frameborder="0" allow="{ALLOW}" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>\n'
           f'    <p class="video-embed-alt"><a class="pl-link" href="https://www.youtube.com/playlist?list={pl}" target="_blank" rel="noopener">Cả Chuyên đề {s} (danh sách phát)</a> · <a href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener">Mở trên YouTube</a></p>\n  </section>\n')
    t = t.replace('<div class="article sheet">\n', '<div class="article sheet">\n' + sec, 1)
    open(f, 'w', encoding='utf-8').write(t); added.append(k)
cnt = {s: sum(1 for k in YT if (k - 1) // 10 + 1 == s) for s in (8, 9, 10)}
for s in (8, 9, 10):
    if not cnt[s]: continue
    f = f'series/s{s}/index.html'; t = open(f, encoding='utf-8').read(); pl = PL[s]
    sec = (f'  <section class="playlist">\n    <p class="video-embed-label">▶ Danh sách phát · {cnt[s]} video</p>\n'
           f'    <div class="video-frame"><iframe src="https://www.youtube-nocookie.com/embed/videoseries?list={pl}&amp;rel=0" title="Hồ Sơ Thiên Hà – Chuyên đề {s}: {NAMES[s]}" loading="lazy" frameborder="0" allow="{ALLOW}" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>\n'
           f'    <p class="video-embed-alt"><a href="https://www.youtube.com/playlist?list={pl}" target="_blank" rel="noopener">Mở danh sách phát trên YouTube</a></p>\n  </section>\n')
    if '<section class="playlist">' in t:
        t = re.sub(r'  <section class="playlist">.*?</section>\n', lambda m: sec, t, count=1, flags=re.S)
    else:
        t = t.replace('  </header>\n  <ol class="kylist">', '  </header>\n' + sec + '  <ol class="kylist">', 1)
    open(f, 'w', encoding='utf-8').write(t)
f = 'series/index.html'; t = open(f, encoding='utf-8').read()
for s in (8, 9, 10):
    if not cnt[s]: continue
    item = (f'<a class="pl-item" href="https://www.youtube.com/playlist?list={PL[s]}" target="_blank" rel="noopener"><span class="pl-n">Chuyên đề {s}</span>'
            f'<b>{NAMES[s]}</b><span class="pl-c">▶ {cnt[s]} video</span></a>')
    pat = re.compile(rf'<a class="pl-item" href="https://www.youtube.com/playlist\?list={PL[s]}".*?</a>')
    t = pat.sub(lambda m: item, t, count=1) if pat.search(t) else t.replace('</div></section></div>', item + '</div></section></div>', 1)
if all(cnt[s] for s in (8, 9, 10)):
    t = t.replace(' Các chuyên đề còn lại sẽ có danh sách phát khi video được đăng.', '')
open(f, 'w', encoding='utf-8').write(t)
print('nhúng video:', added, '| số video DS phát:', cnt)

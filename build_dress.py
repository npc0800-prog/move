"""從「跟著咕咕動一動」(index.html) 產生「咕咕變裝秀」(../dress-up/index.html)。
兩個遊戲是同一份程式：<html data-app="dress"> 時只有裝扮、沒有出題。
改了 index.html 之後執行：python3 build_dress.py"""
import os, shutil

here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(here, "..", "dress-up")
s = open(os.path.join(here, "index.html"), encoding="utf-8").read()

def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)

rep('<html lang="zh-Hant" data-app="move">', '<html lang="zh-Hant" data-app="dress">')
rep("<title>跟著咕咕動一動</title>", "<title>咕咕變裝秀</title>")
rep('<h1>跟著咕咕動一動<small>測試版</small></h1>', '<h1>咕咕變裝秀</h1>')
s = s.replace('content="跟著咕咕動一動"', 'content="咕咕變裝秀"')

os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8").write(s)
model = "pose_landmarker_lite.task"
if not os.path.exists(os.path.join(out_dir, model)):
    shutil.copy(os.path.join(here, model), os.path.join(out_dir, model))
print("dress-up/index.html 已產生（%d 字元）" % len(s))

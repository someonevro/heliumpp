#!/usr/bin/env python3
"""Damaged workspace prefs must not crash the browser (0178). In a private Xvfb display:
1. helium.workspaces starts with a non-dict entry and the active id names no workspace (EnsureDefault);
2. switching to a workspace whose saved tab group entry is not a dict (Restore) opens its tab.
Run from the project root: python3 -I scripts/test_workspaces_bad_pref.py"""
import sys, json, os, shutil, subprocess, time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
PORT, DISP = 9371, ":97"

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cdp import WS  # noqa: E402

xvfb = subprocess.Popen(["Xvfb", DISP, "-screen", "0", "1200x800x24"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
prof = os.path.join(BUILD, "profile-badws"); shutil.rmtree(prof, ignore_errors=True); os.makedirs(prof + "/Default")
workspaces = ["not a dict", {"id": "w2", "name": "Two",
                             "tabs": [{"url": "about:blank#ws2", "group": 0}], "groups": [5]}]
json.dump({"helium": {"completed_onboarding": True, "privacy_mode": "medium",
                      "workspaces": workspaces, "workspaces_active": "nope"}},
          open(prof + "/Default/Preferences", "w"))
env = dict(os.environ, DISPLAY=DISP, XDG_CONFIG_HOME=BUILD + "/xdg/config", XDG_CACHE_HOME=BUILD + "/xdg/cache")
b = subprocess.Popen([os.environ.get("HELIUM_BIN", BUILD + "/src/out/Default/helium"), "--user-data-dir=" + prof, "--ozone-platform=x11", "--no-sandbox",
                      "--disable-gpu", "--no-first-run", "--remote-debugging-port=%d" % PORT, "about:blank"],
                     env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
fails = 0
def check(ok, what):
    global fails
    fails += not ok
    print("PASS" if ok else "FAIL", what)
def wait(pred, timeout=15):
    end = time.time() + timeout
    while time.time() < end:
        try:
            v = pred()
            if v: return v
        except OSError:
            pass
        time.sleep(0.25)
    return None
try:
    ver = wait(lambda: json.load(urllib.request.urlopen("http://127.0.0.1:%d/json/version" % PORT)), 20)
    check(bool(ver) and b.poll() is None, "browser starts with a non-dict first workspace")
    ws = WS(ver["webSocketDebuggerUrl"])
    targets = lambda: ws.call("Target.getTargets")["result"]["targetInfos"]
    side = wait(lambda: next((t for t in targets() if t["url"].startswith("chrome://helium-sidebar")), None))
    s = ws.call("Target.attachToTarget", {"targetId": side["targetId"], "flatten": True})["result"]["sessionId"]
    ev = lambda js: ws.call("Runtime.evaluate", {"expression": js, "returnByValue": True}, s)["result"]["result"].get("value")
    APP = "document.querySelector('helium-sidebar-app')"
    wait(lambda: ev("!!%s?.proxy_?.handler" % APP))  # the page loads after the window opens
    ev(APP + ".proxy_.handler.switchWorkspace('w2')")
    opened = wait(lambda: any(t["url"].endswith("#ws2") for t in targets()), 10)
    check(bool(opened) and b.poll() is None, "switching to a workspace with a non-dict group opens its tab")
finally:
    b.terminate(); xvfb.terminate()
    try: b.wait(10)
    except subprocess.TimeoutExpired: b.kill()
sys.exit(1 if fails else 0)

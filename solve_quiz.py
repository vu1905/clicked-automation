import subprocess
import time
import re
import xml.etree.ElementTree as ET

ADB = r"D:\LDPlayer\LDPlayer14\adb.exe"

def run_adb(cmd):
    full_cmd = f'"{ADB}" {cmd}'
    res = subprocess.run(full_cmd, shell=True, capture_output=True, text=True, encoding='utf-8', errors='ignore')
    return res.stdout

def tap(x, y):
    run_adb(f"shell input tap {x} {y}")

def get_current_question():
    time.sleep(1)
    run_adb("shell uiautomator dump /sdcard/q_dump.xml")
    content = run_adb("shell cat /sdcard/q_dump.xml")
    
    # parse XML
    try:
        root = ET.fromstring(content)
    except Exception as e:
        print("XML parse error:", e)
        return None, []
    
    nodes = root.findall(".//*[@content-desc]")
    question_text = ""
    options = []
    
    for n in nodes:
        desc = n.attrib.get("content-desc", "")
        bounds = n.attrib.get("bounds", "")
        if "Điểm\n" in desc:
            question_text = desc
        elif re.match(r"^[A-D]\.", desc):
            # parse bounds [x1,y1][x2,y2]
            m = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", bounds)
            if m:
                x1, y1, x2, y2 = map(int, m.groups())
                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2
                options.append((desc, center_x, center_y))
                
    return question_text, options

print("Ready")

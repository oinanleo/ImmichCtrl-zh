#!/usr/bin/env python3
"""把中文资源打进 ImmichCtrl 上游源码（幂等，可重复执行）。"""
import re, shutil, sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
HERE = Path(__file__).parent

# 1. 中文字符串资源（整文件覆盖）
res_zh = ROOT / 'app/src/main/res/values-zh'
res_zh.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / 'strings.xml', res_zh / 'strings.xml')
print('values-zh/strings.xml 已写入')

# 2. locales_config.xml 加 zh
lc = ROOT / 'app/src/main/res/xml/locales_config.xml'
t = lc.read_text(encoding='utf-8')
if 'android:name="zh"' not in t:
    t = t.replace('    <locale android:name="de" />',
                  '    <locale android:name="de" />\n    <locale android:name="zh" />')
    lc.write_text(t, encoding='utf-8')
    print('locales_config.xml 已加 zh')
else:
    print('locales_config.xml 已有 zh')

# 3. AndroidManifest 两处硬编码标签改为资源引用
mf = ROOT / 'app/src/main/AndroidManifest.xml'
t = mf.read_text(encoding='utf-8')
t = t.replace('android:label="View in ImmichCtrl"', 'android:label="@string/view_in_immichctrl"')
t = t.replace('android:label="Upload to Immich"', 'android:label="@string/upload_to_immich"')
mf.write_text(t, encoding='utf-8')
print('AndroidManifest 标签已改为资源引用')

# 4. 英文 strings.xml 末尾补两条资源（供其他语言回退）
vals = ROOT / 'app/src/main/res/values/strings.xml'
t = vals.read_text(encoding='utf-8')
added = []
if 'name="view_in_immichctrl"' not in t:
    added.append('    <string name="view_in_immichctrl">View in ImmichCtrl</string>')
if 'name="upload_to_immich"' not in t:
    added.append('    <string name="upload_to_immich">Upload to Immich</string>')
if added:
    t = t.replace('</resources>', '\n'.join(added) + '\n</resources>')
    vals.write_text(t, encoding='utf-8')
    print('values/strings.xml 已补', len(added), '条')
else:
    print('values/strings.xml 已齐')

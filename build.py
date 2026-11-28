#!/usr/bin/env python3
"""Build the GitHub Pages version of the kids' page from the Apps Script files.
Usage: python3 -I build.py API_URL OUT_DIR
API_URL = the Apps Script web app URL ending in /exec.
Writes OUT_DIR/index.html (kids; add ?coach=1 for the coach page), OUT_DIR/manifest.json and OUT_DIR/.nojekyll."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, '..', 'apps-script')
api, out = sys.argv[1], sys.argv[2]
s = open(os.path.join(src, 'index.html')).read()
for name in ('wireframes', 'voice'):
    p = os.path.join(src, name + '.html')
    s = s.replace("<?!= include('%s') ?>" % name, open(p).read() if os.path.exists(p) else '')
old = "var MODE = '<?= mode ?>';"
assert old in s
s = s.replace(old, "var MODE = /[?&]coach=1/.test(location.search) ? 'coach' : 'kid';\nvar API_URL = %s;" % json.dumps(api))
s = s.replace('<base target="_top">\n', '')
s = s.replace('<title>BIOGLOW Notebook</title>', '<title>BIOGLOW Notebook</title>\n<link rel="manifest" href="manifest.json">\n'
              '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="BIOGLOW">\n<meta name="theme-color" content="#0f1b2d">')
assert '<?' not in s, 'unreplaced template tag'
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w').write(s)
json.dump({"name": "BIOGLOW Notebook", "short_name": "BIOGLOW", "start_url": "./", "display": "standalone",
           "background_color": "#0f1b2d", "theme_color": "#0f1b2d"}, open(os.path.join(out, 'manifest.json'), 'w'))
open(os.path.join(out, '.nojekyll'), 'w').close()
print('built', os.path.getsize(os.path.join(out, 'index.html')), 'bytes')

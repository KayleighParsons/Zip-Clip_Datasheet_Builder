"""Make a QR code for each installation video link in index.html (VIDEOS).
Run from the repo folder:  python tools/make_qr.py   (needs: pip install qrcode[pil])"""
import json, os, re, qrcode
src = open('index.html', encoding='utf-8').read()
block = re.search(r'var VIDEOS = (\{.*?\});', src, re.S).group(1)
videos = json.loads(re.sub(r',\s*}', '}', block)) if block.strip(' {}\n') else {}
os.makedirs('media/qr', exist_ok=True)
for fam, url in videos.items():
    q = qrcode.QRCode(border=1, box_size=10, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url); q.make(fit=True)
    q.make_image(fill_color='#3C3A3C', back_color='white').save(f'media/qr/{fam}.png')
    print(fam, url)

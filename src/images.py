"""Grade the renders and write every size the site uses. Usage: python3 src/images.py RENDER_DIR [name ...]"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
SRC = sys.argv[1]; NAMES = sys.argv[2:] or 'offshore fabrication bridge highrise plant mep fitout digital control twin room'.split()
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'images'); W = (640, 1100, 1600, 2400)
def grade(im, seed=1):
    """soft glow on lights, gentle blue shadows, fine grain"""
    k = im.width / 2400; a = np.asarray(im.convert('RGB'), np.float32) / 255
    hot = np.clip((a.max(2, keepdims=True) - .74) / .26, 0, 1) * a; h = Image.fromarray((hot * 255).astype('uint8')); g = 0
    for r, w in ((8, .30), (32, .26), (110, .22)): g = g + np.asarray(h.filter(ImageFilter.GaussianBlur(max(1, r * k))), np.float32) / 255 * w
    a = 1 - (1 - a) * (1 - np.clip(g, 0, 1)); l = a.mean(2, keepdims=True)
    a = a + (1 - l) ** 3 * np.array([-.006, .004, .016]); a = np.clip(a, 0, 1); a = a * .86 + .14 * (a * a * (3 - 2 * a)); a = l + (a - l) * 1.06
    a += np.random.default_rng(seed).normal(0, .006, a.shape[:2])[..., None]; return Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8'))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n in NAMES:
        p = f'{SRC}/{n}.png'; p = p if os.path.exists(p) else f'{SRC}/p_{n}.png'; im = grade(Image.open(p))
        for w in W:
            r = im.resize((w, w * 9 // 16), Image.LANCZOS); r.save(f'{OUT}/{n}-{w}.avif', quality=54 if w < 2400 else 48, speed=5); r.save(f'{OUT}/{n}-{w}.webp', quality=74 if w < 2400 else 68, method=5)
            if w == 1100: r.save(f'{OUT}/{n}-1100.jpg', quality=80, optimize=True, progressive=True)
        o = im.resize((1200, 675), Image.LANCZOS).crop((0, 22, 1200, 652)); s = np.asarray(o, np.float32); x = np.linspace(0, 1, 1200)[None, :, None]; s = s * (.34 + .66 * np.clip(x * 1.5, 0, 1)); o = Image.fromarray(s.astype('uint8'))
        from PIL import ImageDraw, ImageFont
        d = ImageDraw.Draw(o); root = os.path.dirname(OUT); lg = Image.open(os.path.join(root, 'logos', 'magnifico-mark.png')).convert('RGBA').resize((66, 68), Image.LANCZOS); o.paste(lg, (64, 60), lg)
        try: f = lambda z, w: (lambda q: (q.set_variation_by_axes([w]), q)[1])(ImageFont.truetype(os.path.join(root, 'fonts', 'manrope.woff2'), z))
        except Exception: f = None
        d.text((146, 62), 'Magnifico', font=f(34, 700), fill='#fff'); d.text((147, 102), 'Consultancy', font=f(19, 500), fill='#c3d0dd')
        d.text((62, 418), 'Engineering intelligence.', font=f(60, 750), fill='#fff'); d.text((62, 488), 'Project certainty.', font=f(60, 750), fill='#fff'); o.save(f'{OUT}/og-{n}.jpg', quality=84, optimize=True)
        print(n, os.path.basename(p), os.path.getsize(f'{OUT}/{n}-1600.avif') // 1024, 'KB')

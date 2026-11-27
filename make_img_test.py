from PIL import Image, ImageDraw
import math, os

# A detailed 3000x2000 test image (noise + shapes) so compression is realistic.
W, H = 3000, 2000
img = Image.new('RGB', (W, H))
px = img.load()
for y in range(0, H, 2):
    for x in range(0, W, 2):
        v = (x * 7 + y * 13) % 255
        n = ((x * 1103515245 + y * 12345) >> 16) & 31
        r = (v + n) % 256
        g = (int(120 + 100 * math.sin(x / 90.0)) + n) % 256
        b = (int(120 + 100 * math.cos(y / 70.0)) + n) % 256
        px[x, y] = (r, g, b)
        if x + 1 < W: px[x + 1, y] = (r, g, b)
        if y + 1 < H: px[x, y + 1] = (r, g, b)
        if x + 1 < W and y + 1 < H: px[x + 1, y + 1] = (r, g, b)

d = ImageDraw.Draw(img)
for i in range(40):
    d.ellipse([i * 60, i * 40, i * 60 + 400, i * 40 + 300], outline=(255, 255, 255), width=3)

out = 'big-test.jpg'
img.save(out, 'jpeg', quality=95)
print(out, os.path.getsize(out))

img.resize((900, 600)).save('small-test.png', 'png')
print('small-test.png', os.path.getsize('small-test.png'))

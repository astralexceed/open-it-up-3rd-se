# The icon of Open It UP 3rd SE: "3SE" in blocks on silver. Own artwork.
# Run from assets/icons: python3 ../../tools/make_icon.py
import struct, io
from PIL import Image, ImageDraw
SILVER_TOP, SILVER_BOTTOM = (0xdc, 0xdf, 0xe4), (0x8c, 0x92, 0x9b)   # brushed silver, light to dark
SILVER = '#c0c6cf'                                                    # the launchers' "It UP"
# "3" en blanco (como en la 2nd y la 3rd); "SE" en negro. Letras de 250 x 480 con trazo de 100.
WHITE = [(55,260,250,100),(205,260,100,480),(55,450,250,100),(55,640,250,100)]
BLACK = [(375,260,250,100),(375,260,100,290),(375,450,250,100),(525,450,100,290),(375,640,250,100),   # S
         (695,260,100,480),(695,260,250,100),(695,450,220,100),(695,640,250,100)]                     # E
def svg():
    r = lambda c,f: ''.join('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x,y,w,h,f) for x,y,w,h in c)
    hexc = lambda c: '#%02x%02x%02x' % c
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>'
            '<rect width="1000" height="1000" rx="140" fill="url(#s)"/>' % (hexc(SILVER_TOP), hexc(SILVER_BOTTOM))
            + r(WHITE,'#fff') + r(BLACK,'#000') + '</svg>')
def render(size):
    s = 4; big = size * s; k = big / 1000
    grad = Image.new('RGBA', (big, big))
    gd = ImageDraw.Draw(grad)
    for y in range(big):
        t = y / max(1, big - 1)
        gd.line((0, y, big, y), fill=tuple(round(a + (b - a) * t) for a, b in zip(SILVER_TOP, SILVER_BOTTOM)) + (255,))
    mask = Image.new('L', (big, big), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0,0,big-1,big-1), radius=int(140*k), fill=255)
    im = Image.new('RGBA', (big, big), (0,0,0,0)); im.paste(grad, (0,0), mask)
    d = ImageDraw.Draw(im)
    for c,f in ((WHITE,'#ffffff'),(BLACK,'#000000')):
        for x,y,w,h in c: d.rectangle((x*k, y*k, (x+w)*k-1, (y+h)*k-1), fill=f)
    return im.resize((size,size), Image.LANCZOS)
def png(size):
    b = io.BytesIO(); render(size).save(b, 'PNG'); return b.getvalue()
open('icon.svg','w').write(svg())
render(1024).save('icon.png')
# .ico con PNG dentro, 6 tamanos
sizes = [16,32,48,64,128,256]; data = [png(z) for z in sizes]
out = struct.pack('<HHH',0,1,len(sizes)); off = 6 + 16*len(sizes)
for z,b in zip(sizes,data):
    out += struct.pack('<BBBBHHII', z%256, z%256, 0, 0, 1, 32, len(b), off); off += len(b)
open('icon.ico','wb').write(out + b''.join(data))
# .icns con PNG dentro
ents = [(b'icp4',16),(b'icp5',32),(b'icp6',64),(b'ic07',128),(b'ic08',256),(b'ic09',512),(b'ic10',1024),
        (b'ic11',32),(b'ic12',64),(b'ic13',256),(b'ic14',512)]
body = b''.join(t + struct.pack('>I', 8+len(p)) + p for t,p in ((t,png(z)) for t,z in ents))
open('icon.icns','wb').write(b'icns' + struct.pack('>I', 8+len(body)) + body)
print(svg())

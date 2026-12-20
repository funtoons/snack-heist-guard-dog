import os, struct, zlib, math
W=1024; S=2; CW=W*S
buf=bytearray(CW*CW*3)
def C(h): return (int(h[1:3],16),int(h[3:5],16),int(h[5:7],16))
def px(x,y,c):
    if 0<=x<CW and 0<=y<CW:
        i=(y*CW+x)*3; buf[i:i+3]=bytes(c)
def rect(x,y,w,h,c):
    x,y,w,h=[int(v*S) for v in (x,y,w,h)]
    row=bytes(c)*max(0,min(CW,x+w)-max(0,x))
    for yy in range(max(0,y),min(CW,y+h)):
        i=(yy*CW+max(0,x))*3; buf[i:i+len(row)]=row
def ellipse(cx,cy,rx,ry,c,rot=0):
    cx,cy,rx,ry=cx*S,cy*S,rx*S,ry*S
    R=int(math.hypot(rx,ry))+2; co,si=math.cos(rot),math.sin(rot)
    A=(co/rx)**2+(si/ry)**2
    for y in range(max(0,int(cy-R)),min(CW,int(cy+R+1))):
        dy=y-cy
        B=2*dy*co*si*(1/rx**2-1/ry**2)
        Cc=(dy*si/rx)**2+(dy*co/ry)**2-1
        disc=B*B-4*A*Cc
        if disc<0: continue
        sq=math.sqrt(disc)
        a=max(0,int(cx+(-B-sq)/(2*A))); b=min(CW-1,int(cx+(-B+sq)/(2*A)))
        if b>=a:
            i=(y*CW+a)*3; buf[i:i+(b-a+1)*3]=bytes(c)*(b-a+1)
def poly(pts,c):
    p=[(x*S,y*S) for x,y in pts]
    ys=[q[1] for q in p]
    for y in range(max(0,int(min(ys))),min(CW,int(max(ys))+1)):
        nodes=[]
        for i in range(len(p)):
            x1,y1=p[i]; x2,y2=p[(i+1)%len(p)]
            if (y1<=y<y2) or (y2<=y<y1):
                nodes.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for i in range(0,len(nodes)-1,2):
            a,b=max(0,int(nodes[i])),min(CW-1,int(nodes[i+1]))
            if b>=a:
                j=(y*CW+a)*3; buf[j:j+(b-a+1)*3]=bytes(c)*(b-a+1)
def line(x1,y1,x2,y2,w,c):
    n=max(2,int(math.hypot(x2-x1,y2-y1)*2))
    for i in range(n+1):
        t=i/n; ellipse(x1+(x2-x1)*t,y1+(y2-y1)*t,w/2,w/2,c)
def curve(pts,w,c):
    for i in range(len(pts)-1): line(*pts[i],*pts[i+1],w,c)
def circ(cx,cy,r,c): ellipse(cx,cy,r,r,c)
INK=C('#2b1a12')
def oellipse(cx,cy,rx,ry,c,rot=0,o=7):
    ellipse(cx,cy,rx+o,ry+o,INK,rot); ellipse(cx,cy,rx,ry,c,rot)
def opoly(pts,c,o=6):
    # outline by thick lines then fill
    for i in range(len(pts)): line(*pts[i],*pts[(i+1)%len(pts)],o*2,INK)
    poly(pts,c)
def star(cx,cy,r,c):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.45
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    opoly(pts,c,3)

# ---- kitchen night ----
rect(0,0,1024,1024,C('#f7d9a8'))
rect(0,0,1024,700,C('#ffe3b3'))
# wall tiles
for x in range(0,1024,128): rect(x,0,4,700,C('#f2c98d'))
for y in range(0,700,116): rect(0,y,1024,4,C('#f2c98d'))
# window with moon (left top)
opoly([(55,55),(300,55),(300,330),(55,330)],C('#1d3557'),8)
circ(235,125,38,C('#fff3b0')); circ(220,115,34,C('#1d3557'))
for sx,sy in [(95,95),(150,160),(105,240),(255,255),(180,80)]:
    star(sx,sy,9,C('#ffe66d'))
rect(172,55,10,275,INK); rect(55,188,245,10,INK)
rect(40,330,275,18,C('#8a5a33'))
# hanging pans / utensils right top
for x in (760,850,940):
    line(x,0,x,70,6,INK)
circ(760,120,52,C('#9aa5b1')); circ(760,120,40,C('#c7ced6')); circ(760,120,16,C('#8a939e'))
ellipse(850,125,34,58,C('#e07a5f')); ellipse(850,125,24,46,C('#f2a18c'))
circ(940,118,46,C('#5b8e7d')); circ(940,118,34,C('#7fb3a0'))
# cabinets top middle
opoly([(360,45),(680,45),(680,215),(360,215)],C('#7fb069'),7)
rect(514,45,8,170,INK)
for x in (485,545): circ(x,140,10,C('#ffd166'))
for x in (395,450,575,630):
    rect(x,75,38,95,C('#6a9a58'))
# floor
rect(0,700,1024,324,C('#b5651d'))
for i in range(-2,10):
    line(i*170,1024,i*170+260,700,5,C('#96500f'))
rect(0,700,1024,10,C('#7c430c'))
# rug
oellipse(430,930,360,72,C('#c0392b'))
oellipse(430,930,300,52,C('#e67e6b'))
oellipse(430,930,225,34,C('#f4c7b3'))

# ---- counter right ----
opoly([(590,520),(1024,520),(1024,900),(590,900)],C('#6a4c93'),8)
rect(565,492,459,42,C('#f4f1de'))
rect(565,492,459,10,C('#ffffff'))
for x in (640,790,925):
    opoly([(x,575),(x+105,575),(x+105,830),(x,830)],C('#7d5ba6'),5)
    circ(x+88,700,9,C('#ffd166'))
# snack jars on counter back
for jx,col in [(640,'#e63946'),(965,'#f4a261')]:
    oellipse(jx,430,42,58,C('#cfe8ef'))
    for dx,dy in [(-18,-20),(15,-28),(0,5),(-15,28),(18,25)]:
        circ(jx+dx,430+dy,15,C(col))
    rect(jx-44,368,88,20,C('#8a5a33'))
# giant tipped cookie jar centre-right on counter
oellipse(765,400,100,95,C('#cfe8ef'),-0.35)
oellipse(765,400,84,80,C('#e8f6f9'),-0.35)
# cookies inside jar
for dx,dy in [(-45,20),(-5,38),(38,15),(-25,-25),(25,-35),(55,45)]:
    circ(765+dx,400+dy,27,C('#d99a4e'))
    for cx,cy in [(-8,-6),(7,4),(0,11)]:
        circ(765+dx+cx,400+dy+cy,4,C('#5b3413'))
# jar mouth rim
ellipse(672,365,30,58,C('#9fc9d6'),-0.5)
ellipse(672,365,19,44,C('#5b3413'),-0.5)
# lid on counter
oellipse(960,505,52,16,C('#e63946'))

# falling cookies trail jar -> tray
for cx,cy,r in [(700,470,24),(655,525,22),(700,580,20),(620,610,19)]:
    circ(cx,cy,r+5,INK); circ(cx,cy,r,C('#d99a4e'))
    for dx,dy in [(-7,-5),(6,3),(0,10)]:
        circ(cx+dx,cy+dy,4,C('#5b3413'))

# ---- raccoon on counter, reaching into jar, sack over shoulder ----
# tail striped behind
curve([(930,520),(985,470),(975,395)],46,INK)
curve([(930,520),(985,470),(975,395)],34,C('#8d99ae'))
for tx,ty in [(972,450),(978,412)]:
    line(tx-16,ty,tx+16,ty-8,14,C('#2b2d42'))
# sack full of snacks
oellipse(945,560,58,66,C('#bc6c25'))
poly([(915,510),(975,510),(955,478),(935,478)],C('#8a4f16'))
for dx,dy in [(-25,-15),(20,-25),(0,20)]:
    circ(945+dx,560+dy,17,C('#d99a4e'))
# body
oellipse(865,520,72,78,C('#8d99ae'),0.25)
oellipse(855,545,46,54,C('#e5e9f0'),0.25)
# feet
oellipse(815,600,34,17,C('#2b2d42')); oellipse(905,602,34,17,C('#2b2d42'))
# arm reaching left into jar mouth
curve([(820,490),(750,430),(690,380)],30,INK)
curve([(820,490),(750,430),(690,380)],20,C('#8d99ae'))
circ(685,375,17,C('#2b2d42'))
# other arm clutching cookie to chest
curve([(900,520),(860,560),(825,555)],28,INK)
curve([(900,520),(860,560),(825,555)],18,C('#8d99ae'))
circ(818,552,26,C('#d99a4e'))
for dx,dy in [(-8,-6),(7,4),(0,11)]: circ(818+dx,552+dy,4,C('#5b3413'))
# head
oellipse(850,395,72,62,C('#a8b3c4'))
# ears
opoly([(795,355),(782,300),(832,330)],C('#8d99ae'),6)
opoly([(895,340),(930,295),(935,360)],C('#8d99ae'),6)
opoly([(800,345),(795,318),(820,335)],C('#f4c7b3'),2)
opoly([(902,338),(920,312),(925,348)],C('#f4c7b3'),2)
# mask
oellipse(850,392,58,30,C('#2b2d42'))
oellipse(822,388,20,17,C('#ffffff')); oellipse(878,388,20,17,C('#ffffff'))
circ(818,390,9,INK); circ(874,390,9,INK)
circ(821,386,3,C('#ffffff')); circ(877,386,3,C('#ffffff'))
# smug brows + muzzle grin
line(800,362,838,372,7,INK); line(862,372,900,360,7,INK)
oellipse(850,432,34,24,C('#e5e9f0'))
oellipse(850,420,13,9,C('#2b1a12'))
curve([(822,438),(850,456),(880,436)],7,INK)
# tooth
poly([(858,448),(872,448),(865,464)],C('#ffffff'))

# ---- big guard dog left/centre ----
# tail wagging with motion arcs
curve([(270,790),(175,820),(140,760)],40,INK)
curve([(270,790),(175,820),(140,760)],28,C('#e8a15c'))
circ(138,755,22,C('#fff1dd'))
# legs / feet (standing proudly)
opoly([(300,760),(385,760),(395,925),(285,925)],C('#e8a15c'),7)
opoly([(440,760),(525,760),(545,925),(435,925)],C('#e8a15c'),7)
oellipse(325,935,72,30,C('#fff1dd')); oellipse(505,935,72,30,C('#fff1dd'))
for x in (300,335,480,515): line(x,918,x,945,6,C('#c98a4b'))
# body
oellipse(415,650,165,185,C('#f0ac64'))
oellipse(415,690,105,135,C('#fff1dd'))
# guard vest panels
opoly([(285,545),(360,520),(375,760),(300,790)],C('#264653'),6)
opoly([(470,520),(545,545),(530,790),(455,760)],C('#264653'),6)
star(322,625,30,C('#ffd166'))
circ(505,625,17,C('#ffd166')); circ(505,625,10,C('#e07a5f'))
# left arm: thumbs-up to viewer
curve([(290,590),(205,640),(175,560)],58,INK)
curve([(290,590),(205,640),(175,560)],44,C('#f0ac64'))
circ(172,545,42,C('#fff1dd'))
# thumb up
oellipse(180,492,19,34,C('#fff1dd'))
for dx in (-26,0,26): circ(172+dx,532,17,C('#fff1dd'))
# right arm holding tray out toward raccoon / under falling cookies
curve([(535,600),(610,640),(650,665)],56,INK)
curve([(535,600),(610,640),(650,665)],42,C('#f0ac64'))
circ(652,668,30,C('#fff1dd'))
# tray piled with cookies
oellipse(665,650,105,24,C('#c7ced6'))
oellipse(665,642,92,18,C('#eef2f5'))
for cx,cy in [(610,622),(660,608),(712,622),(638,632),(688,634)]:
    circ(cx,cy,27,C('#d99a4e'))
    for dx,dy in [(-8,-6),(7,4),(0,11)]: circ(cx+dx,cy+dy,4,C('#5b3413'))
# head
# floppy ears
oellipse(300,375,52,115,C('#8a5a33'),0.35)
oellipse(540,375,52,115,C('#8a5a33'),-0.35)
oellipse(305,390,30,85,C('#a9713f'),0.35)
oellipse(535,390,30,85,C('#a9713f'),-0.35)
oellipse(420,380,155,140,C('#f0ac64'))
# spot patch over one eye
oellipse(322,322,50,44,C('#c97b3d'),0.3)
# muzzle big grin, tongue out
oellipse(420,455,98,68,C('#fff1dd'))
oellipse(420,418,34,24,C('#2b1a12'))
circ(408,410,8,C('#ffffff'))
curve([(340,455),(375,492),(420,505),(465,492),(500,455)],10,INK)
# tongue lolling below grin
oellipse(458,518,27,34,C('#ef6f8f'),-0.25)
line(458,496,462,542,5,C('#d94f70'))
# dopey happy eyes: one wink, one wide looking at viewer
oellipse(345,338,30,36,C('#ffffff'))
circ(355,344,15,INK); circ(361,336,5,C('#ffffff'))
oellipse(490,338,30,36,C('#ffffff'))
circ(500,344,15,INK); circ(506,336,5,C('#ffffff'))
# raised proud brows
curve([(300,300),(335,282),(368,296)],10,INK)
curve([(452,292),(488,276),(522,292)],10,INK)
# rosy cheeks
oellipse(315,430,28,17,C('#f2a18c')); oellipse(525,430,28,17,C('#f2a18c'))
# guard cap askew
opoly([(315,272),(420,205),(545,258),(530,300),(420,258),(330,305)],C('#264653'),7)
opoly([(500,285),(610,300),(600,330),(495,318)],C('#1d3557'),6)
star(425,255,26,C('#ffd166'))
# collar + tag
curve([(330,520),(420,552),(510,520)],22,C('#e63946'))
circ(420,552,20,C('#ffd166')); star(420,552,12,C('#e07a5f'))

# crumbs + paw prints trail to counter (heist evidence)
for cx,cy in [(560,905),(610,880),(665,905),(720,875),(545,845),(700,835)]:
    circ(cx,cy,7,C('#d99a4e'))
for cx,cy,a in [(180,960,0.4),(255,985,-0.3),(600,960,0.3),(680,985,-0.2)]:
    oellipse(cx,cy,20,14,C('#7c430c'),a)
    for dx,dy in [(-18,-16),(0,-22),(18,-16)]:
        circ(cx+dx,cy+dy,7,C('#7c430c'))
# sparkle pride marks around dog head
for sx,sy in [(225,235),(645,255)]:
    star(sx,sy,20,C('#ffd166'))
# cheese + sausage snacks spilling from sack onto counter
oellipse(985,640,34,24,C('#ffd166'))
circ(975,635,7,C('#e0a800')); circ(995,648,6,C('#e0a800'))
curve([(600,505),(640,485),(675,505)],20,C('#c0392b'))

# downsample 2x
out=bytearray(W*W*3)
for y in range(W):
    for x in range(W):
        for ch in range(3):
            s=0
            for dy in (0,1):
                base=((2*y+dy)*CW+2*x)*3+ch
                s+=buf[base]+buf[base+3]
            out[(y*W+x)*3+ch]=s//4
raw=b''.join(b'\x00'+bytes(out[y*W*3:(y+1)*W*3]) for y in range(W))
def chunk(t,d):
    return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,W,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
os.makedirs('/output',exist_ok=True)
open('/output/entry.png','wb').write(png)
print(len(png))

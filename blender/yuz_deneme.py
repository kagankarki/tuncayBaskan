import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from karakter import *
cik = sys.argv[sys.argv.index('--') + 1]
temizle(); render_ayar(620, 700, 24)
b = Baba()
govde_yap(kumas('Beyaz', '#f4f3f0'), b.gov); bisiklet_yaka(mat('Beyaz', ''), b.gov)
fon('#33486b'); ortam('#8fa6c8', .45)
alan('A', (-3.5, -5, 3.5), (0, 0, -.3), 420, 3, '#fff1df'); alan('B', (4, -4, 1), (0, 0, -.5), 130, 4, '#dbe7ff'); alan('C', (2.5, 2.5, 3.5), (0, 0, 0), 350, 2)
b.yuz()
for i, z in enumerate((0, .6)):
    b.don(z); 
    if i == 0: kamera((0, -9, -.4), (0, 0, -.55), 75)
    bpy.context.scene.render.filepath = f'{cik}/yuz{i}.jpg'; bpy.ops.render.render(write_still=True)

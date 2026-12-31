# Kareleri döngülü mp4'e ve ilk karesini kapak görseline çevirir: python videoya_cevir.py <kare klasörü>
import sys, subprocess, imageio_ffmpeg as f
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
K = Path(sys.argv[1]); C = Path(__file__).parent.parent / 'assets' / 'web'
N = dict(ajan=100, mudur=64, kaptan=80, kasif=92, model=84, kral=116, sofor=80)
def cevir(ad):
    if len(list((K / ad).glob('*.jpg'))) != N[ad]:
        return f'{ad}: EKSİK KARE'
    o = C / f'anim-{ad}.mp4'
    p = subprocess.run([f.get_ffmpeg_exe(), '-y', '-framerate', '20', '-i', str(K / ad / '%04d.jpg'), '-c:v', 'libx264', '-crf', '21', '-preset', 'slow', '-profile:v', 'main', '-level', '4.0', '-g', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', str(o)], capture_output=True, text=True)
    Image.open(K / ad / '0000.jpg').save(C / f'anim-{ad}.webp', quality=82)
    return f'{ad}: {"tamam" if p.returncode == 0 else p.stderr[-300:]} {o.stat().st_size // 1024} KB'
istenen = sys.argv[2:] or list(N)
with ThreadPoolExecutor(3) as h:
    print(*h.map(cevir, istenen), sep='\n')

# Siteyi bu bilgisayarda açar: python yerel_sunucu.py  ->  http://localhost:5178
# iPhone'un video ve şarkı çalabilmesi için gereken "Range" isteklerini de destekler.
import os, re, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

class S(SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes'); self.send_header('Cache-Control', 'no-cache'); super().end_headers()
    def do_GET(self):
        m = re.fullmatch(r'bytes=(\d*)-(\d*)', self.headers.get('Range', '')); yol = self.translate_path(self.path)
        if not m or not os.path.isfile(yol) or not (m[1] or m[2]):
            return super().do_GET()
        n = os.path.getsize(yol)
        a, b = (int(m[1]), min(int(m[2] or n - 1), n - 1)) if m[1] else (max(0, n - int(m[2])), n - 1)
        if a > b:
            self.send_response(416); self.send_header('Content-Range', f'bytes */{n}'); self.send_header('Content-Length', '0'); return self.end_headers()
        self.send_response(206); self.send_header('Content-Type', self.guess_type(yol)); self.send_header('Content-Range', f'bytes {a}-{b}/{n}'); self.send_header('Content-Length', str(b - a + 1)); self.end_headers()
        with open(yol, 'rb') as f:
            f.seek(a); kalan = b - a + 1
            while kalan and (p := f.read(min(65536, kalan))):
                try: self.wfile.write(p)
                except ConnectionError: return
                kalan -= len(p)
    def log_message(self, *a): pass

os.chdir(os.path.dirname(os.path.abspath(__file__)))
# Yalnızca bu bilgisayardan erişilir; aynı wifi'daki telefondan bakmak için: python yerel_sunucu.py 0.0.0.0
ThreadingHTTPServer((sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1', 5178), S).serve_forever()

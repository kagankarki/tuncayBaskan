# Kullanım: blender -b -P sahneler.py -- <çıktı klasörü> <sahne> onizle|<başlangıç> <adım>
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from karakter import *

S, T, P = math.sin, math.tau, math.pi
KARE = dict(ajan=100, mudur=64, kaptan=80, kasif=92, model=84, kral=116, sofor=80)


def gec(t, a, b):
    return yumusak(a, b, t)


def tepe(t, a, b, c, d):
    return gec(t, a, b) * (1 - gec(t, c, d))


def kirpma(t, *anlar, g=.018):
    return max([max(0, 1 - abs(t - a) / g) for a in anlar] + [0])


def isiklar(guc=1, sicak='#fff0df', soguk='#dbe7ff'):
    return [alan('A', (-4, -6, 3.8), (0, 0, -1), 620 * guc, 3.5, sicak), alan('B', (4.5, -4.5, .8), (0, 0, -1), 190 * guc, 4, soguk),
            alan('C', (2.8, 2.6, 4), (0, 0, -.4), 420 * guc, 2)]


def smokin(b):
    m = kumas('Smokin', '#1b2236', '#f4f3f0', '#0d111c', .36, -3.55)
    govde_yap(m, b.gov)
    papyon(b.gov)
    return kumas('SmokinKol', '#1b2236')


def indir(k, yan):
    k.git((yan * 1.30, -.10, -4.2), (yan * .6, .8, 0), (-yan, 0, 0))


def ajan():
    b = Baba(); m = smokin(b)
    fon('#8797b0'); w = ortam('#a9b8d0', .45); L = isiklar()
    man = mat('Beyaz', '')
    sag = Kol(1, b.gov, el_yap('ElS', 'yumruk', -1), m, man); sol = Kol(-1, b.gov, el_yap('ElL', 'yumruk', 1), m, man)
    X, Y = 1.62, -.75
    silindir('Kordon', (X, Y, 4), (X, Y, 1.5), .02, m=mat('Kablo', '#15151a'))
    silindir('Abajur', (X, Y, 1.05), (X, Y, 1.62), .62, .22, mat('Abajur', '#c23b3b', .4))
    amp = mat('Ampul', '#ffe2a0', isik=9)
    kure('Ampul', (X, Y, 1.05), .22, amp)
    lamba = bpy.data.lights.new('Lamba', 'POINT'); lamba.energy = 130; lamba.color = hex3('#ffd9a0'); lamba.shadow_soft_size = .3
    lo = bpy.data.objects.new('Lamba', lamba); lo.location = (X, Y - .1, .75); bagla(lo)
    zincir = bos('Zincir', (X, Y, 0))
    silindir('Z', (0, 0, -.42), (0, 0, 1.1), .018, m=mat('Altin', '#d9a93a', .3, metal=1), ebeveyn=zincir)
    kure('Top', (0, 0, -.46), .07, mat('Altin', ''), zincir)
    ak = mat('GozAk', '').node_tree.nodes['Principled BSDF']; ak.inputs['Emission Color'].default_value = (1, .96, .9, 1)
    guc = [l.data.energy for l in L]
    kamera((0, -11.5, -.7), (.12, 0, -.95), 50)

    def poz(t):
        cek = max(tepe(t, .38, .42, .43, .47), tepe(t, .80, .84, .85, .89))
        el = tepe(t, .24, .36, .90, .99)
        karanlik = .42 <= t < .84
        zincir.location.z = -.24 * cek
        h = V((1.30, -.10, -4.0)).lerp(V((X, Y - .02, -.98 - .24 * cek)), el)
        h += V((.25, -.5, 0)) * S(P * el) * .6
        sag.git(h, (.9, .5, -.6), (-.4, -1, 0), (-.05, .05, 1) if el > .5 else None)
        indir(sol, -1)
        for l, g in zip(L, guc):
            l.data.energy = g * (.012 if karanlik else 1)
        w.inputs[1].default_value = .025 if karanlik else .45
        lamba.energy = 0 if karanlik else 130
        amp.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0 if karanlik else 9
        ak.inputs['Emission Strength'].default_value = .75 if karanlik else 0
        bakis = -.62 * tepe(t, .02, .06, .11, .15) + .62 * tepe(t, .13, .17, .21, .26)
        if karanlik:
            bakis = -.5 * tepe(t, .52, .54, .60, .62) + .5 * tepe(t, .61, .64, .70, .73)
        b.don(bakis * .55 + .30 * el * (not karanlik), 0, 0)
        b.yuz((bakis * .75 + .15 * el, .12 * el * (not karanlik)), kirpma(t, .16, .49, .57, .77, .95), (.35 * abs(bakis), .35 * abs(bakis)))
    return poz


def mudur():
    b = Baba(); m = smokin(b)
    fon('#8a7260'); ortam('#dcc4ac', .4); isiklar(.95, '#ffeed8')
    b.kok.location.y = .5
    ahsap = mat('Ahsap', '#6e2f14', .35)
    kutu('Masa', (0, -1.55, -3.10), (9, 2.6, .24), ahsap, pah=.06)
    kutu('MasaOn', (0, -2.7, -4.4), (8.6, .2, 2.5), mat('Ahsap2', '#54210d', .4))
    for x, y in ((-2.6, 1.0), (2.7, .8)):
        kutu('Cerceve', (x, 3.05, y), (1.25, .08, 1.5), mat('Cerceve', '#3b1709', .4), pah=.03)
        kutu('Resim', (x, 2.99, y), (.95, .05, 1.2), mat('Resim' + str(x), '#e8d6b4' if x < 0 else '#7ba0b8'), pah=0)
    tabela = bos('Tabela', (-.95, -2.55, -2.98))
    kutu('T', (0, 0, .30), (3.0, .16, .60), mat('Tabela', '#14233f', .35), tabela, .05, (-.15, 0, 0))
    yazi3('KARAR: BENİM DEDİĞİM', (0, -.13, .31), .215, mat('Altin', '#f0c560', .35), tabela, (P / 2 - .15, 0, 0))
    bardak = bos('Bardak', (2.35, -1.9, -2.98))
    silindir('B', (0, 0, .06), (0, 0, .50), .15, .19, mat('Cay', '#a3350c', .08), bardak)
    silindir('B2', (0, 0, .50), (0, 0, .58), .19, .20, mat('Cam', '#e8d9c8', .05), bardak)
    silindir('Tabak', (0, 0, 0), (0, 0, .05), .30, .36, mat('Beyaz', ''), bardak)
    kagit = kutu('Kagit', (1.05, -2.0, -2.965), (1.1, .9, .02), mat('Beyaz', ''), pah=0)
    ses = mat('Beyaz', '')
    sag = Kol(1, b.gov, el_yap('ElS', 'yumruk', -1), m, ses); sol = Kol(-1, b.gov, el_yap('ElL', 'acik', 1), m, ses)
    muhur = bos('Muhur')
    silindir('M', (0, 0, -.42), (0, 0, -.30), .24, .24, mat('Kirmizi', '#b5202c', .4), muhur)
    silindir('M', (0, 0, -.30), (0, 0, .16), .07, .08, ahsap, muhur); kure('M', (0, 0, .24), .14, ahsap, muhur)
    kam = kamera((0, -11.8, .1), (0, 0, -1.15), 50); k0 = kam.location.copy()

    def poz(t):
        kalk = tepe(t, .10, .38, .46, .52)
        vur = max(0, 1 - (t - .52) / .28) if t >= .52 else 0
        zipla = abs(S((t - .52) * 42)) * vur ** 2 if vur else 0
        el = V((1.12, -1.75, -2.78)).lerp(V((1.75, -.75, -.55)), kalk)   # gov uzayında
        sag.git(el - V((0, .5, 0)), (1, .3, -.5), (0, -1, -.1), (0, -.25, 1))
        muhur.location = el + V((0, -.12, .34 + .10))
        sol.git((-1.35, -2.0, -3.15), (-1, .3, .2), (0, 0, -1), (.35, -1, .05))
        tabela.location.z = -2.98 + .16 * zipla; tabela.rotation_euler = (0, .05 * zipla, 0)
        bardak.location.z = -2.98 + .26 * zipla; bardak.rotation_euler = (0, -.16 * zipla, 0)
        kam.location = k0 + V((0, 0, .07 * S(t * 90) * vur ** 2))
        ciddi = tepe(t, .12, .32, .60, .70)
        b.don(.10 * kalk - .04, .10 * tepe(t, .46, .53, .60, .75) - .08 * kalk, -.07 * kalk)
        b.yuz((.12 * kalk, -.05), kirpma(t, .06, .72, .90), (-.55 * ciddi + .5 * tepe(t, .70, .78, .90, .98),) * 2, uykulu=.45 * ciddi)
    return poz


def kaptan():
    b = Baba(); beyaz = kumas('Beyaz', '#f6f5f2')
    govde_yap(beyaz, b.gov); bisiklet_yaka(beyaz, b.gov)
    fon('#7cc8ee', y=9, taban=-6); ortam('#dff0ff', .38); isiklar(.95, '#ffe2c0')
    n, by = 90, 16
    vs = [((i / n - .5) * by * 1.5, (j / n) * 13 - 6, 0) for j in range(n + 1) for i in range(n + 1)]
    fs = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
    me = bpy.data.meshes.new('Su'); me.from_pydata(vs, [], fs); su = bpy.data.objects.new('Su', me); puruzsuz(su); bagla(su)
    me.materials.append(mat('Su', '#0f86c9', .12))
    pembe = mat('Pembe', '#ff4fa0', .22)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.62, minor_radius=.44, major_segments=80, minor_segments=32, location=(0, 0, -2.62))
    sim = bpy.context.object; puruzsuz(sim); sim.data.materials.append(pembe); sim.parent = b.kok
    for i in range(8):
        a = T * i / 8 + .2
        kure('Bant', (S(a) * 1.62, -math.cos(a) * 1.62, -2.62), (.10, .455, .455), mat('BantB', '#fff2f8', .25), b.kok, don=(0, 0, a))
    # kaptan şapkası
    sp = bos('Sapka', (0, .10, .98), b.bas); sp.rotation_euler = (-.10, .05, 0)
    silindir('Serit', (0, 0, -.12), (0, 0, .14), 1.0, 1.0, mat('Siyah', '#15171f', .4), sp)
    sb = kure('Tepe', (0, .02, .30), (1.22, 1.20, .30), beyaz, sp)
    kure('Siper', (0, -.92, -.13), (.72, .46, .05), mat('Siyah', ''), sp, don=(.30, 0, 0))
    al = mat('Altin', '#e5b33c', .3, metal=.8)
    kure('Rozet', (0, -1.05, .22), (.17, .07, .17), al, sp)
    silindir('Kordon', (0, 0, -.13), (0, 0, -.08), 1.03, 1.03, al, sp)
    # ördek
    or_ = bos('Ordek', (2.9, -1.6, -2.6)); sari = mat('Sari', '#ffcf23', .3)
    kure('o', (0, 0, .18), (.42, .32, .28), sari, or_); kure('o', (-.24, 0, .58), .24, sari, or_)
    kure('o', (-.50, 0, .55), (.13, .11, .05), mat('Turuncu', '#f27a18', .4), or_)
    for y in (-.17, .17):
        kure('o', (-.36, y, .64), .04, mat('Siyah', ''), or_)
    sag = Kol(1, b.gov, el_yap('ElS', 'acik', -1), beyaz, kisa=True); sol = Kol(-1, b.gov, el_yap('ElL', 'acik', 1), beyaz, kisa=True)
    kamera((0, -11.8, .3), (.1, 0, -.85), 47)

    def dalga(x, y, t):
        return .13 * S(x * 1.1 + T * t) + .09 * S(y * 1.7 - T * 2 * t) + .05 * S((x + y) * 2.6 + T * 2 * t)

    def poz(t):
        for v in me.vertices:
            v.co.z = -2.72 + dalga(v.co.x, v.co.y, t)
        me.update()
        b.kok.location = (0, 0, .16 * S(T * t)); b.kok.rotation_euler = (.03 * S(T * t + 1), .065 * S(T * t + .6), .12 * S(T * t))
        or_.location = (2.75, -1.7 + .2 * S(T * t), -2.72 + dalga(2.75, -1.7, t)); or_.rotation_euler = (0, .14 * S(T * t + 1), .4 * S(T * t))
        sel = tepe(t, .18, .32, .66, .80)
        d = V((1.62, -.55, -2.42)); hed = V((1.02, -.95, -.02))
        h = d.lerp(hed, sel) + V((.35, -.4, 0)) * S(P * sel)
        sag.git(h, (1, .1, -.45), (.1, -.35, -1) if sel > .5 else (0, 0, -1), V((.6, -.8, 0)).lerp(V((-.75, -.10, .55)), sel))
        sol.git((-1.62, -.55, -2.42), (-1, .3, .1), (0, 0, -1), (-.6, -.8, 0))
        b.don(-.12 * S(T * t) + .06 * sel, -.05 * sel, -.05 * S(T * t))
        b.yuz((.1 * S(T * t), 0), kirpma(t, .10, .55, .88), (.45 * sel, .45 * sel), uykulu=.1)
    return poz


def kasif():
    b = Baba(); mor = kumas('Mor', '#a3abd9')
    govde_yap(mor, b.gov); bisiklet_yaka(mor, b.gov)
    fon('#7a4527', y=4.5); ortam('#9a6a4c', .55)
    alan('A', (-4, -6, 3), (0, 0, -1), 620, 3, '#ffe6c8'); alan('B', (4.5, -2.5, -2.5), (0, 0, -1), 300, 2, '#ff8a3a'); alan('C', (-3, 3, 1.5), (0, 0, -.5), 420, 2, '#ff8a3a')
    random.seed(4); kaya = mat('Kaya', '#6a3a22', .95)
    for i in range(26):
        x = random.uniform(-6.5, 6.5); r = random.uniform(.16, .5); u = random.uniform(.7, 2.6)
        silindir('Sarkit', (x, random.uniform(2.2, 4), 4.2), (x + .05, 3, 3.2 - u), r, .03, kaya, pah=0)
    for i in range(16):
        x = random.choice((-1, 1)) * random.uniform(2.3, 6)
        o = kure('Tas', (x, random.uniform(.6, 3), random.uniform(-4.4, -2.9)), random.uniform(.5, 1.2), kaya)
        for v in o.data.vertices:
            v.co *= 1 + .25 * noise.noise(v.co * 2 + V((i, 0, 0)))
    kas = bos('Kask', (0, .10, .52), b.bas); sari = mat('Sari', '#ffc21f', .28)
    k = kure('K', (0, 0, -.06), (1.17, 1.24, .98), sari, kas, 48)
    import bmesh
    g = bmesh.new(); g.from_mesh(k.data); bmesh.ops.delete(g, geom=[v for v in g.verts if v.co.z < .02], context='VERTS'); g.to_mesh(k.data); g.free()
    silindir('Kenar', (0, -.05, -.02), (0, -.05, .05), 1.28, 1.24, sari, kas)
    for x in (-.34, 0, .34):
        kure('Cizgi', (x, .05, .10), (.06, 1.10, .90 - abs(x) * .28), sari, kas)
    silindir('Fener', (0, -1.05, .40), (0, -1.34, .40), .22, .26, mat('Siyah', '#1a1b20', .4), kas)
    silindir('FenerI', (0, -1.33, .40), (0, -1.36, .40), .21, .21, mat('FenerI', '#fff3c8', isik=14), kas)
    fs = spot('Fener', (0, -1.4, .40), (0, -9, -.6), 900, 50, '#fff0c0'); fs.parent = kas
    v_el = el_yap('Saka', 'zafer', 1); v_el.scale = (1.5,) * 3
    silindir('SakaKol', (0, 0, -3.2), (0, 0, 0), .20, .13, mat('El', ''), v_el)
    sag = Kol(1, b.gov, el_yap('ElS', 'acik', -1), mor, kisa=True); sol = Kol(-1, b.gov, el_yap('ElL', 'yumruk', 1), mor, kisa=True)
    kamera((0, -11.8, -.2), (.1, 0, -.62), 47)

    def poz(t):
        yon = -.62 * tepe(t, .02, .16, .30, .44) + .62 * tepe(t, .36, .50, .60, .72)
        cik = tepe(t, .20, .30, .76, .81)
        v_el.location = (.72, 1.0, -.9 + 2.20 * cik)
        v_el.rotation_euler = (0, .16 + .13 * S(t * T * 9) * cik, 0)
        yukari = tepe(t, .72, .77, .86, .94)
        b.don(yon, .05 - .10 * yukari, 0)
        sag.git(V((1.32, -.2, -3.95)), (1, .6, 0), (-1, 0, 0))
        sol.git((-1.32, -.2, -3.95), (-1, .6, 0), (1, 0, 0))
        b.yuz((yon * .55 + .35 * yukari, .30 * yukari), kirpma(t, .01, .33, .70, .90), (.3 + .6 * yukari, .3 + .9 * yukari))
    return poz


def model():
    b = Baba(); kir = kumas('Polo', '#a80f2a')
    govde_yap(kir, b.gov); polo_yaka(mat('PoloY', '#8d0a20', .8), b.gov)
    fon('#eac3b4'); w = ortam('#ffe9e0', .32); isiklar(.74, '#ffe6cc')
    siyah = mat('Siyah', '#17181d', .4); yumus = []
    for x in (-3.0,):
        s = bos('Softbox', (x, 1.0, .95)); s.rotation_euler = (0, 0, -.5 if x > 0 else .5)
        kutu('S', (0, 0, 0), (1.5, .35, 1.9), siyah, s, .08)
        m = mat('Yumusak', '#fff6e8', isik=1.2); kutu('S2', (0, -.19, 0), (1.32, .04, 1.72), m, s, .02)
        silindir('Ayak', (0, .1, -.9), (0, .1, -6), .05, m=siyah, ebeveyn=s)
    tel = bos('Telefon', (1.75, -4.2, -1.75)); tel.rotation_euler = (.12, -.10, .42)
    kutu('Tel', (0, 0, .45), (.62, .09, 1.22), mat('TelK', '#e9e2d6', .3), tel, .04)
    kutu('Lens', (-.17, -.05, .90), (.22, .06, .24), siyah, tel, .03)
    fl = mat('FlasL', '#ffffff', isik=.2); kure('Flas', (.02, -.06, .96), .045, fl, tel)
    e = el_yap('TelEl', 'yumruk', 1); e.parent = tel; e.location = (.05, .16, -.25); e.scale = (1.1,) * 3
    silindir('TelKol', (.05, .16, -.3), (.5, .3, -3), .14, .22, mat('El', ''), tel)
    flas = alan('FlasI', (.6, -7.5, .6), (0, 0, -.5), 0, 1.0)
    # etrafa bakması gereken yönü gösteren tabela
    ok = bos('Ok', (2.12, -3.1, .55)); altin = mat('SariT', '#ffc42e', .4)
    kutu('Tb', (0, 0, 0), (1.35, .10, .56), altin, ok, .05); yazi3('BURAYA', (0, -.07, .0), .25, siyah, ok)
    silindir('OkU', (0, 0, -.26), (0, 0, -.62), .30, .01, altin, ok, 0)
    sag = Kol(1, b.gov, el_yap('ElS', 'yumruk', -1), kir, kisa=True); sol = Kol(-1, b.gov, el_yap('ElL', 'acik', 1), kir, kisa=True)
    kamera((0, -11.8, -.3), (.1, 0, -.75), 47)
    poz_ = [(-.85, 0, -.06, -.4), (-.25, -.30, .10, -.1), (-1.05, .10, .05, -.6)]

    def poz(t):
        g = [tepe(t, .02, .10, .30, .36), tepe(t, .32, .40, .62, .68), tepe(t, .64, .72, .92, .98)]
        z = sum(q[0] * k for q, k in zip(poz_, g)); x = sum(q[1] * k for q, k in zip(poz_, g))
        y = sum(q[2] * k for q, k in zip(poz_, g)); bz = sum(q[3] * k for q, k in zip(poz_, g))
        b.don(z, x, y)
        f = max(max(0, 1 - abs(t - a) / .018) for a in (.20, .50, .82))
        flas.data.energy = 1500 * f; fl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .2 + 60 * f
        ok.location.z = .62 + .10 * S(T * 4 * t)
        b.kok.rotation_euler = (0, .035 * S(T * t), -.10 * g[0] + .10 * g[1] - .12 * g[2])
        sag.git((1.30, -.45, -3.35), (1, .5, 0), (-.8, 0, -.3), (-.6, -.2, -.5))
        kafa = g[0] + g[2]
        h = V((-1.30, -.35, -3.5)).lerp(V((-1.12, .28, -.42)), min(1, kafa)) + V((-.5, -.2, 0)) * S(P * min(1, kafa))
        sol.git(h, (-1, -.2, -.1), (1, 0, 0), (.35, .1, 1) if kafa > .5 else (0, 0, -1))
        b.yuz((bz * .5, .25 * g[1]), kirpma(t, .34, .66, .99), (.5 * g[0] + .7 * g[1], .1 * g[0] + .7 * g[1] + .5 * g[2]), uykulu=.4)
    return poz


def kral():
    b = Baba(); yes = kumas('Yesil', '#24382c')
    govde_yap(yes, b.gov); polo_yaka(mat('YesilY', '#1b2b21', .8), b.gov)
    fon('#a9cbe2'); ortam('#dcecf7', .34); isiklar(.8)
    kol = mat('Koltuk', '#a93c50', .85)
    kutu('Sirt', (0, 1.15, -1.9), (4.3, .9, 4.4), kol, pah=.4)
    for x in (-2.15, 2.15):
        kutu('KolK', (x, -.2, -3.1), (.85, 2.9, 1.5), kol, pah=.36)
    kutu('Minder', (0, -.5, -3.75), (3.6, 2.6, .9), mat('Minder', '#8f2f43', .85), pah=.25)
    altin = mat('Altin', '#efb52f', .25, metal=.85)
    tac = bos('Tac', (0, .12, 1.05), b.bas); tac.rotation_euler = (-.08, .10, 0)
    silindir('Halka', (0, 0, -.18), (0, 0, .20), .93, 1.0, altin, tac)
    renk = ('#d42b3f', '#2b6fd4', '#33a35c')
    for i in range(9):
        a = T * i / 9
        silindir('Uc', (S(a) * .95, -math.cos(a) * .95, .15), (S(a) * 1.08, -math.cos(a) * 1.08, .78), .30, .03, altin, tac, 0)
        kure('Tas', (S(a) * 1.09, -math.cos(a) * 1.09, .82), .085, altin, tac)
        kure('Tas', (S(a) * .985, -math.cos(a) * .985, .02), .085, mat('Tas' + str(i % 3), renk[i % 3], .1), tac)
    # siyah kablolu kulaklık
    ks = mat('Siyah', '#0e0f13', .35)
    for s in (1, -1):
        kure('Kulaklik', (s * 1.0, -.10, -.12), (.09, .12, .12), ks, b.bas)
        silindir('KSap', (s * 1.0, -.16, -.14), (s * 1.0, -.20, -.42), .042, .034, ks, b.bas, 0)
        boru('Kablo', [(s * 1.0, -.20, -.40), (s * 1.02, -.34, -.9), (s * .86, -.66, -1.45), (s * .42, -.88, -1.85), (0, -.98, -2.25)], .026, ks, b.kok)
    boru('Kablo', [(0, -.98, -2.22), (.05, -1.02, -2.6), (.5, -1.3, -2.9), (1.15, -1.7, -3.02)], .026, ks, b.kok)
    kure('Ayrim', (0, -.98, -2.24), (.05, .05, .09), ks, b.kok)
    # bilgisayar
    gri = mat('Laptop', '#c4c9d1', .3, metal=.5)
    kutu('Klavye', (0, -1.75, -3.12), (2.1, 1.35, .09), gri, pah=.03)
    ek = bos('Ekran', (0, -2.40, -3.08)); ek.rotation_euler = (.20, 0, 0)
    kutu('E', (0, 0, .60), (2.1, .07, 1.20), gri, ek, .03)
    kure('Logo', (0, -.04, .62), (.14, .02, .14), mat('Logo', '#ffffff', isik=1.4), ek)
    ei = alan('EkranI', (0, -2.2, -2.4), (0, 0, -.2), 26, 1.2, '#a8d4ff')
    # balonlar
    def balon(metin, yer, boy, w_, renk_, yazi_, kuyruk):
        o = bos('Balon', yer)
        kutu('B', (0, 0, 0), (w_, .16, boy * 2.3), mat('Balon' + renk_, renk_, .5), o, .12)
        silindir('Q', (kuyruk * .30 * w_, 0, -boy * .9), (kuyruk * .52 * w_, 0, -boy * 1.9), .17, .01, mat('Balon' + renk_, ''), o, 0)
        yazi3(metin, (0, -.10, 0), boy, mat('Yz' + yazi_, yazi_, .5), o)
        return o
    b1 = balon('BABA!', (-2.25, -1.8, .75), .40, 1.95, '#ffffff', '#1a1613', -1)
    b2 = balon('BABAAA!', (-2.45, -1.8, .75), .40, 2.6, '#ffffff', '#c0202f', -1)
    b3 = balon('DUYDUM.', (2.10, -1.8, .62), .30, 1.75, '#ffe08a', '#1a1613', -1)
    sag = Kol(1, b.gov, el_yap('ElS', 'yumruk', -1), yes); sol = Kol(-1, b.gov, el_yap('ElL', 'yumruk', 1), yes)
    kamera((0, -11.8, .1), (0, 0, -.75), 45)

    def pat(o, k):
        k = k + .18 * S(P * min(1, k)) if k < 1 else 1
        o.scale = (max(k, .001),) * 3

    def poz(t):
        pat(b1, tepe(t, .20, .235, .36, .39)); pat(b2, tepe(t, .46, .495, .64, .67)); pat(b3, tepe(t, .72, .76, .93, .97))
        dur = max(tepe(t, .21, .24, .38, .42), tepe(t, .47, .50, .66, .70))   # duyunca donuyor
        kay = max(tepe(t, .26, .29, .34, .37), tepe(t, .52, .55, .62, .65))   # yalnız gözü kayıyor
        ritim = S(T * 8 * t) * (1 - dur)
        b.don(.05 * S(T * 4 * t) * (1 - dur), .09 + .035 * ritim, .045 * S(T * 4 * t) * (1 - dur))
        tik = S(T * 20 * t) * (1 - dur)
        sag.git((.55, -1.72, -3.22 + .05 * tik), (1, .2, .1), (0, 0, -1), (-.15, -1, 0))
        sol.git((-.55, -1.72, -3.22 - .05 * tik), (-1, .2, .1), (0, 0, -1), (.15, -1, 0))
        sinsi = tepe(t, .71, .76, .92, .97)
        b.yuz((-.78 * kay + .55 * sinsi, -.30 * (1 - kay) * (1 - sinsi) + .05), kirpma(t, .10, .42, .69, .98), (.1 + .6 * kay + .7 * sinsi, .1 + .2 * kay), uykulu=.15)
        ei.data.energy = 26 + 5 * S(T * 6 * t)
    return poz


def ekose():
    m = mat('Ekose', '#b9606c', .85)
    t = m.node_tree; L = t.links.new; son = None
    c = t.nodes.new('ShaderNodeTexCoord')
    for yon in ('X', 'Z'):
        w = t.nodes.new('ShaderNodeTexWave'); w.bands_direction = yon; w.inputs['Scale'].default_value = 2.3
        L(c.outputs['Object'], w.inputs['Vector'])
        g = t.nodes.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .80; L(w.outputs['Fac'], g.inputs[0])
        x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; k = t.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = .6
        L(g.outputs[0], k.inputs[0]); L(k.outputs[0], x.inputs[0])
        if son: L(son, x.inputs[6])
        else: x.inputs[6].default_value = (*hex3('#b9606c'), 1)
        x.inputs[7].default_value = (*hex3('#f3dcd8'), 1); son = x.outputs[2]
    L(son, t.nodes['Principled BSDF'].inputs['Base Color'])
    return m


def cocuk_yap(ust):
    """Omuzda oturan küçük çocuk."""
    ten = mat('CTen', '#e8b592', .5, sss=.12); sac = mat('CSac', '#2a1c16', .7); gom = ekose(); kot = mat('Kot', '#7fa6c4', .85); siyah = mat('Bebek', '')
    c = bos('Cocuk', (0, .55, .12), ust)
    kaynastir('CGovde', [kure('c', (0, .05, 1.0), (.62, .46, .75)), kure('c', (0, .05, .35), (.58, .50, .55)), kure('c', (.40, .05, 1.38), .26), kure('c', (-.40, .05, 1.38), .26)], .035, 14, gom, c)
    for s in (1, -1):
        kutu('CYaka', (s * .15, -.30, 1.66), (.26, .05, .16), gom, c, .02, (-.4, s * .4, s * .3))
        boru('CBacak', [(s * .32, .15, .10), (s * .80, -.05, -.85), (s * .86, -.75, -1.38), (s * .70, -1.38, -1.75), (s * .64, -1.42, -2.45)], .25, kot, c)
        kure('CAyak', (s * .64, -1.55, -2.72), (.19, .32, .17), mat('Beyaz', '#f4f3f0', .7), c)
    b = bos('CBas', (0, .02, 1.72), c)
    kaynastir('CKafa', [kure('c', (0, 0, .70), (.70, .68, .70)), kure('c', (0, -.10, .46), (.60, .56, .46)), kure('c', (0, -.67, .52), (.085, .09, .075)),
                        kure('c', (.70, .05, .55), (.09, .15, .19)), kure('c', (-.70, .05, .55), (.09, .15, .19)), silindir('c', (0, .04, -.25), (0, .04, .3), .24, .24, pah=0)], .028, 8, ten, b)
    h = kure('CSac', (0, .07, .80), (.76, .75, .71), sac, b, 64)
    import bmesh
    g = bmesh.new(); g.from_mesh(h.data)
    # kâkül çizgisi: önde alında, yanlarda kulağın üstünde biter
    bmesh.ops.delete(g, geom=[v for v in g.verts if v.co.z < (.20 + .05 * math.sin(v.co.x * 9) if v.co.y < -.18 else -.10 - .35 * yumusak(0, .5, v.co.y))], context='VERTS')
    g.to_mesh(h.data); g.free()
    k = h.modifiers.new('k', 'SOLIDIFY'); k.thickness = .06; k.offset = -1
    goz = []
    for s in (1, -1):
        e = bos('CGoz', (s * .25, -.575, .66), b)
        kure('g', (0, 0, 0), (.115, .07, .135), mat('GozAk', ''), e); kure('g', (0, -.045, 0), (.078, .04, .092), siyah, e); kure('g', (.028, -.083, .038), .018, mat('Parilti', ''), e)
        boru('CKas', [(s * .13, -.665, .87), (s * .25, -.65, .90), (s * .37, -.59, .87)], .022, sac, b, [.6, 1, .5])
        kure('CYanak', (s * .37, -.52, .43), (.10, .05, .07), mat('Yanak', '#e2937c', .6), b)
        goz.append(e)
    boru('CAgiz', [(-.19, -.60, .335), (-.10, -.645, .275), (0, -.66, .255), (.10, -.645, .275), (.19, -.60, .335)], .024, mat('CDudak', '#8e3a36', .6), b, [.5, 1, 1.1, 1, .5])
    kol = []
    for s in (1, -1):
        o = bos('CKol', (s * .50, .03, 1.42), c)
        silindir('CK', (0, 0, 0), (0, 0, .78), .20, .15, gom, o); kure('CK', (0, 0, 0), .20, gom, o)
        kure('CEl', (0, 0, .93), (.14, .10, .17), ten, o)
        for i in range(4):
            silindir('CP', ((i - 1.5) * .065, 0, 1.0), ((i - 1.5) * .11, 0, 1.20), .036, .03, ten, o)
        silindir('CP', (-s * .10, 0, .92), (-s * .24, 0, 1.02), .038, .032, ten, o)
        kol.append(o)
    return c, b, goz, kol


def sofor():
    b = Baba(); beyaz = kumas('Beyaz', '#f4f3f0')
    govde_yap(beyaz, b.gov); bisiklet_yaka(beyaz, b.gov)
    # gençlik: saç koyu, sakal gölgesi hafif
    for n in mat('Sac', '').node_tree.nodes:
        if n.type == 'VALTORGB':
            n.color_ramp.elements[0].color = (*hex3('#14100e'), 1); n.color_ramp.elements[1].color = (*hex3('#43362f'), 1)
    d = b.y['kafa'].data.color_attributes['renk'].data; ten = V(hex3('#d79c77'))
    for q in d:
        r = V(q.color[:3])
        if r.x - r.z < .22:
            q.color = (*r.lerp(ten, .55), 1)
    c, cb, cgoz, ckol = cocuk_yap(b.kok)
    fon('#f0cf9f', y=8, taban=-7); ortam('#ffe6c4', .45)
    p = mat('FonM', '').node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = (*hex3('#ffd9a6'), 1); p.inputs['Emission Strength'].default_value = .42
    for x in (-5.4, 5.4):
        kutu('Cim', (x, 4.2, -5.3), (7.2, 6, 3.2), mat('Cim', '#4d6b34', .95), pah=.3)
    alan('A', (-5, -7, 5), (0, 0, 0), 900, 4, '#ffe9cf'); alan('B', (5, -5, 1), (0, 0, 0), 240, 4, '#ffd9c4'); alan('C', (3, 4, 6), (0, 0, 1), 700, 2.5, '#ffc88a')
    random.seed(11)
    for i in range(34):   # arka ağaçlar
        kure('Agac', (random.uniform(-8.5, 8.5), random.uniform(5.2, 6.6), random.uniform(-2.6, -.2)), random.uniform(.8, 1.5), mat('Agac' + str(i % 2), ('#2f4327', '#3b5230')[i % 2], .95), dilim=32)
    cicek = []
    for sira, (y, z, renkler) in enumerate([(4.0, -2.0, ('#f2d44a', '#f7e58c')), (2.9, -2.9, ('#b3202f', '#d63a45')), (.9, -3.6, ('#f3b9c4', '#fbe0e2'))]):
        for yan in (-1, 1):
            for i in range(16):
                x = yan * random.uniform(1.9 + (.5 if sira == 2 else 0), 6.6)
                o = bos('Cicek', (x, y + random.uniform(-.4, .4), z + random.uniform(-.35, .45)))
                kure('Yaprak', (0, .1, -.35), (.5, .4, .5), mat('Agac0', ''), o, 12)
                for j in range(5):
                    a = T * j / 5
                    kure('Gul', (S(a) * .22, -.25, math.cos(a) * .20 + random.uniform(-.05, .05)), random.uniform(.11, .17), mat('Gul' + renkler[j % 2], renkler[j % 2], .7), o, 12)
                cicek.append((o, random.uniform(0, T)))
    dir_ = mat('Direk', '#eef0ee', .4)
    for x, y in ((-3.3, 2.2), (-2.1, 4.6)):
        silindir('Direk', (x, y, -6), (x, y, 1.9), .07, m=dir_)
        for dx, dz in ((-.42, 2.05), (.42, 2.05), (0, 2.5)):
            silindir('DirekK', (x, y, 1.75), (x + dx, y, dz), .04, m=dir_); kure('Kure', (x + dx, y, dz + .15), .32, mat('Kure', '#fff3dc', .3, isik=.7))
    yap = [(bos('Petal', (0, 0, 0)), random.uniform(-3.8, 3.8), random.uniform(-3, 1), random.random()) for _ in range(12)]
    for o, *_ in yap:
        kure('p', (0, 0, 0), (.09, .02, .06), mat('Gul#f3b9c4', ''), o, 10)
    sag = Kol(1, b.gov, el_yap('ElS', 'yumruk', -1), beyaz, kisa=True); sol = Kol(-1, b.gov, el_yap('ElL', 'yumruk', 1), beyaz, kisa=True)
    kamera((0, -14.2, .3), (0, 0, .12), 47)

    def poz(t):
        a = T * 4 * t   # yürüyüş: dört adım
        b.kok.location = (.12 * S(a / 2), 0, .10 * abs(S(a / 2)))
        b.kok.rotation_euler = (0, .035 * S(a / 2), .05 * S(a / 2))
        c.location.z = .12 + .07 * abs(S(a / 2 - .35)); c.rotation_euler = (.03 * S(a), -.045 * S(a / 2), 0)
        for k, s in ((sag, 1), (sol, -1)):   # ayak bileklerini tutar
            k.git((s * .86, -.86, -2.74), (s, .35, -.35), (-s, .25, 0), (-s * .25, -.55, .8))
        sal = S(T * 6 * t)
        ckol[0].rotation_euler = (-.10, .62 + .36 * sal, 0)
        ckol[1].rotation_euler = (-.10, -.75 - .20 * S(T * 4 * t + 1), 0)
        cb.rotation_euler = (.05, .07 * S(a / 2 + .5), .16 * S(T * t))
        kp = kirpma(t, .22, .70, g=.02)
        for e in cgoz:
            e.scale.z = 1 - .9 * kp
        yukari = tepe(t, .42, .52, .74, .84)   # baba yukarı, çocuğa bakar
        b.don(.12 * S(T * t) * (1 - yukari), -.13 * yukari, .03 * S(a / 2))
        b.yuz((.1 * S(T * t), .32 * yukari), kirpma(t, .12, .38, .90), (.25 + .5 * yukari,) * 2)
        for o, f in cicek:
            o.rotation_euler.y = .06 * S(T * t + f)
        for o, x, y, f in yap:
            p = (f + t) % 1
            o.location = (x + .5 * S(T * (p + f)), y, 4.6 - 9 * p); o.rotation_euler = (T * p * 2, T * p, f * 6)
    return poz


a = sys.argv[sys.argv.index('--') + 1:]
cik, ad, mod = a[:3]
temizle()
poz = globals()[ad]()
bpy.context.view_layer.update()
sc = bpy.context.scene
N = KARE[ad]
if mod == 'onizle':
    render_ayar(480, 384, 12)
    for i, t in enumerate([float(q) for q in a[3].split(',')]):
        poz(t); sc.render.filepath = f'{cik}/on_{ad}_{i}.jpg'; bpy.ops.render.render(write_still=True)
else:
    render_ayar(960, 768, 24)
    for k in range(int(mod), N, int(a[3])):
        poz(k / N); sc.render.filepath = f'{cik}/kare/{ad}/{k:04d}.jpg'; bpy.ops.render.render(write_still=True)

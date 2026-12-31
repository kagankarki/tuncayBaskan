# Karakter ve ortak yardımcılar. Yüz -Y yönüne bakar, kafanın merkezi (0,0,0).
import bpy, math, random
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree

V = Vector


def temizle():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def hex3(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)


_mat = {}


def mat(ad, renk, puruz=.55, sss=0, isik=0, metal=0):
    m = bpy.data.materials.get(ad)
    if m:
        return m
    m = bpy.data.materials.new(ad)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    c = (*hex3(renk), 1)
    b.inputs['Base Color'].default_value = c
    b.inputs['Roughness'].default_value = puruz
    b.inputs['Metallic'].default_value = metal
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = (.12, .04, .02)
    if isik:
        b.inputs['Emission Color'].default_value = c
        b.inputs['Emission Strength'].default_value = isik
    return m


def bagla(o, ebeveyn=None):
    if o.name not in bpy.context.scene.collection.objects:
        bpy.context.scene.collection.objects.link(o)
    if ebeveyn:
        o.parent = ebeveyn
    return o


def bos(ad, yer=(0, 0, 0), ebeveyn=None):
    o = bpy.data.objects.new(ad, None)
    o.location = yer
    return bagla(o, ebeveyn)


def puruzsuz(o):
    for p in o.data.polygons:
        p.use_smooth = True


def kure(ad, yer, r, m=None, ebeveyn=None, dilim=32, don=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=dilim, ring_count=dilim // 2)
    o = bpy.context.object
    o.name = ad
    if isinstance(r, (int, float)):
        r = (r, r, r)
    o.data.transform(Matrix.Diagonal((*r, 1)))
    o.location = yer
    o.rotation_euler = don
    puruzsuz(o)
    if m:
        o.data.materials.append(m)
    if ebeveyn:
        o.parent = ebeveyn
    return o


def kutu(ad, yer, b, m=None, ebeveyn=None, pah=.04, don=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name = ad
    o.data.transform(Matrix.Diagonal((*b, 1)))
    o.location = yer
    o.rotation_euler = don
    if pah:
        k = o.modifiers.new('pah', 'BEVEL')
        k.width = pah
        k.segments = 4
        puruzsuz(o)
    if m:
        o.data.materials.append(m)
    if ebeveyn:
        o.parent = ebeveyn
    return o


def silindir(ad, a, b, r1, r2=None, m=None, ebeveyn=None, pah=.02):
    a, b = V(a), V(b)
    r2 = r1 if r2 is None else r2
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=r1, radius2=r2, depth=(b - a).length)
    o = bpy.context.object
    o.name = ad
    o.location = (a + b) / 2
    o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = (b - a).to_track_quat('Z', 'Y')
    puruzsuz(o)
    if pah:
        k = o.modifiers.new('pah', 'BEVEL')
        k.width = pah
        k.segments = 3
        k.limit_method = 'ANGLE'
    if m:
        o.data.materials.append(m)
    if ebeveyn:
        o.parent = ebeveyn
    return o


def boru(ad, noktalar, r, m=None, ebeveyn=None, incelt=None, kapali=False):
    """Noktalardan geçen yumuşak tüp. incelt: nokta başına yarıçap çarpanı."""
    c = bpy.data.curves.new(ad, 'CURVE')
    c.dimensions = '3D'
    c.bevel_depth = r
    c.bevel_resolution = 6
    c.use_fill_caps = True
    s = c.splines.new('NURBS')
    s.points.add(len(noktalar) - 1)
    for i, p in enumerate(noktalar):
        s.points[i].co = (*p, 1)
        s.points[i].radius = incelt[i] if incelt else 1
    s.use_endpoint_u = not kapali
    s.use_cyclic_u = kapali
    s.order_u = 3
    s.resolution_u = 10
    o = bpy.data.objects.new(ad, c)
    if m:
        c.materials.append(m)
    return bagla(o, ebeveyn)


def kaynastir(ad, parcalar, voxel=.03, tekrar=6, m=None, ebeveyn=None):
    """Parçaları tek, dikişsiz bir yüzeye çevirir."""
    bpy.ops.object.select_all(action='DESELECT')
    for p in parcalar:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parcalar[0]
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.join()
    o = bpy.context.object
    o.name = ad
    o.data.materials.clear()
    r = o.modifiers.new('v', 'REMESH')
    r.mode = 'VOXEL'
    r.voxel_size = voxel
    s = o.modifiers.new('s', 'SMOOTH')
    s.factor = .5
    s.iterations = tekrar
    bpy.ops.object.modifier_apply(modifier='v')
    bpy.ops.object.modifier_apply(modifier='s')
    puruzsuz(o)
    if m:
        o.data.materials.append(m)
    if ebeveyn:
        o.parent = ebeveyn
    return o


def yumusak(a, b, x):
    t = max(0, min(1, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def cizgi_uzaklik(p, L):
    en = 9
    for a, b in zip(L, L[1:]):
        d = b - a
        t = max(0, min(1, (p - a).dot(d) / d.length_squared))
        en = min(en, (p - a - d * t).length)
    return en


# ------------------------------------------------------------------ kafa
def kafa_yap(ust):
    K = kure
    T = [
        K('k', (0, .14, .28), (.90, 1.0, .95)),
        K('k', (0, -.08, -.36), (.84, .82, .84)),
        K('k', (0, -.42, -.92), (.50, .40, .30)),
        K('k', (.38, -.50, -.38), (.36, .34, .34)), K('k', (-.38, -.50, -.38), (.36, .34, .34)),
        K('k', (.46, -.12, -.74), (.36, .46, .34)), K('k', (-.46, -.12, -.74), (.36, .46, .34)),
        K('k', (0, -.70, -.64), (.38, .18, .20)),
        silindir('k', (0, .16, -1.9), (0, .10, -.6), .56, .56, pah=0),
    ]
    taban = kaynastir('Taban', T, .032, 45)
    P = [taban,
        K('k', (.30, -.70, .27), (.30, .17, .12), don=(0, 0, .22)), K('k', (-.30, -.70, .27), (.30, .17, .12), don=(0, 0, -.22)),
        K('k', (0, -.80, .12), (.12, .16, .22)), K('k', (0, -.92, -.08), (.13, .18, .24)),
        K('k', (0, -1.03, -.27), (.165, .19, .165)),
        K('k', (.135, -.93, -.33), (.11, .15, .10)), K('k', (-.135, -.93, -.33), (.11, .15, .10)),
    ]
    for s in (1, -1):
        P.append(K('k', (s * .95, .08, -.06), (.08, .19, .28), don=(-.15, 0, s * -.5)))
        P.append(K('k', (s * .92, .04, -.30), (.07, .11, .11)))
    k = kaynastir('Kafa', P, .028, 9)

    # Yüzdeki çizgiler: gülümseme kıvrımı, göz altı, alın
    kiv = []
    for s in (1, -1):
        kiv += [([V((s * x, y, z)) for x, y, z in L], g, d) for L, g, d in [
            ([(.20, -.90, -.32), (.37, -.86, -.48), (.47, -.72, -.70)], .05, .040),
            ([(.16, -.86, -.13), (.32, -.90, -.21), (.50, -.76, -.13)], .035, .028),
            ([(.62, -.62, .04), (.74, -.50, .08)], .022, .020),
            ([(.62, -.62, -.02), (.75, -.50, -.05)], .022, .020),
            ([(.075, -.93, .20), (.085, -.90, .36)], .024, .020)]]
    kiv += [([V((x, -.86 + .22 * abs(x), z + .05 * abs(x))) for x in (-.45, -.2, 0, .2, .45)], .022, .012) for z in (.60, .74)]
    me = k.data
    nr = [v.normal.copy() for v in me.vertices]
    for v, n in zip(me.vertices, nr):
        if v.co.y < -.3:
            d = sum(der * math.exp(-(cizgi_uzaklik(v.co, L) / g) ** 2) for L, g, der in kiv)
            v.co -= n * d
    me.update()
    bvh = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices for p in me.polygons])

    def yuzey(x, z, dis=0):
        yer, n, _, _ = bvh.ray_cast(V((x, -4, z)), V((0, 1, 0)))
        return yer + n * dis

    # Ten rengi: sakal gölgesi, yanak ve burunda kızarıklık, göz altı
    ten, sakal, pembe, golge = (V(hex3(c)) for c in ('#d79c77', '#857c78', '#cf7a62', '#a8705a'))
    A = me.color_attributes.new('renk', 'FLOAT_COLOR', 'POINT')
    for v in me.vertices:
        x, y, z = v.co
        ax = abs(x)
        cene = yumusak(-.46, -.62, z + .28 * ax - .10 * yumusak(.0, .5, ax)) * yumusak(.42, .10, y) * yumusak(-1.36, -1.16, z)
        yan = yumusak(.62, .78, ax) * yumusak(.0, -.25, z) * yumusak(.15, -.1, y) * yumusak(-1.36, -1.16, z)
        s = min(1, max(cene, yan)) * (.80 + .45 * noise.noise(v.co * 24))
        p = .55 * math.exp(-((ax - .46) ** 2 + (z + .30) ** 2) / .05) * (y < -.3) + .5 * math.exp(-(x * x + (z + .30) ** 2) / .03) * (y < -.9)
        g = .55 * math.exp(-((ax - .34) ** 2 / .05 + (z + .13) ** 2 / .009)) * (y < -.4)
        c = ten.lerp(golge, g).lerp(pembe, min(p, .6)).lerp(sakal, max(0, min(s, .85)))
        A.data[v.index].color = (*c, 1)
    m = mat('Ten', '#d79c77', .5, sss=.12)
    n = m.node_tree.nodes.new('ShaderNodeVertexColor')
    n.layer_name = 'renk'
    m.node_tree.links.new(n.outputs[0], m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    me.materials.append(m)

    # Saç: kafanın kopyası, saç bölgesinde dışarı şişer
    sac = bpy.data.objects.new('Sac', me.copy())
    bagla(sac)
    sm = sac.data
    sm.materials.clear()
    sm.materials.append(sac_mat())
    SR = sm.color_attributes['renk']
    nr = [v.normal.copy() for v in sm.vertices]
    for v, n in zip(sm.vertices, nr):
        x, y, z = v.co
        ax = abs(x)
        # saç çizgisi: önde yüksek, şakaklarda biraz geri, favori önünde aşağı
        cizgi = .74 + .10 * yumusak(.25, .52, x) + .05 * yumusak(.25, .52, -x) - .80 * yumusak(.56, .84, ax)
        on = yumusak(-.04, .05, z - cizgi) if y < -.05 else 0
        arka = yumusak(.16, .34, y) * yumusak(-.66, -.42, z)
        ust_ = yumusak(.16, .30, z) * yumusak(-.2, .0, y)
        fav = yumusak(.70, .80, ax) * yumusak(-.24, -.06, z) * yumusak(-.34, -.22, y) * yumusak(-.02, -.10, y)
        t = max(on, arka, fav * .45, ust_)
        kulak = math.exp(-((ax - 1.0) ** 2 * .6 + (y - .06) ** 2 + (z + .10) ** 2 * .75) / .045)
        t *= 1 - .97 * min(1, kulak * 1.3)
        # tutamlar yana doğru taranmış
        tel = noise.noise(V((x * 2.2 + y, y * 7, z * 3))) * .05 + noise.noise(V((x * 5, y * 19, z * 7))) * .022
        renk_ = yumusak(.45, .85, z) * yumusak(1.0, .62, ax)
        SR.data[v.index].color = (renk_, 0, 0, 1)
        v.co += n * (-.03 + t * (.070 + .10 * yumusak(.6, 1.1, z) + tel))

    # Kaşlar: kalın ve koyu
    kas = mat('Kas', '#3b302b', .9)
    parca = []
    for s in (1, -1):
        N = [(.115, .285), (.24, .330), (.38, .345), (.52, .310), (.645, .215)]
        e = bos(f'KasE{s}')
        o = boru(f'Kas{s}', [yuzey(s * x, z, .004) for x, z in N], .056, kas, e, [.75, 1.1, 1.1, .85, .30])
        parca.append(e)

    # Gözler
    goz = []
    for s in (1, -1):
        e = bos(f'Goz{s}', (s * .335, -.655, .045))
        kure('Ak', (0, 0, 0), .178, mat('GozAk', '#f3ece4', .15), e)
        bak = bos(f'Bak{s}', (0, 0, 0), e)
        kure('Iris', (0, -.128, 0), (.083, .056, .083), mat('Iris', '#4a2c1a', .15), bak)
        kure('Bebek', (0, -.158, 0), (.043, .032, .043), mat('Bebek', '#0b0706', .05), bak)
        kure('Parilti', (.030, -.190, .034), .013, mat('Parilti', '#ffffff', .1, isik=2), bak)
        kapaklar = []
        for ad, yon in (('Ust', 1), ('Alt', -1)):
            k2 = kure(ad, (0, 0, 0), .193, None, e)
            # yarım küre bırak
            import bmesh
            b = bmesh.new()
            b.from_mesh(k2.data)
            bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.z * yon < -.004], context='VERTS')
            b.to_mesh(k2.data)
            b.free()
            c = k2.modifiers.new('k', 'SOLIDIFY')
            c.thickness = .022
            c.offset = 1
            k2.data.materials.append(mat('Kapak', '#c4866a', .5, sss=.1))
            kapaklar.append(k2)
        goz.append((bak, *kapaklar))

    # Ağız: dişler görünen, yukarı kıvrılan gülümseme
    agiz = bos('Agiz')
    n = 25
    X = [-.35 + .70 * i / (n - 1) for i in range(n)]
    zu = lambda x: -.640 + .62 * x * x
    zl = lambda x: -.775 + 1.68 * x * x
    kat = [0, .12, .35, .62, .64, .85, 1]
    vs, fs = [], []
    for x in X:
        for q in kat:
            vs.append(yuzey(x, zu(x) + (zl(x) - zu(x)) * q, .010))
    g = len(kat)
    for i in range(n - 1):
        for j in range(g - 1):
            fs.append((i * g + j, i * g + j + 1, (i + 1) * g + j + 1, (i + 1) * g + j))
    dm = bpy.data.meshes.new('Dis')
    dm.from_pydata(vs, [], fs)
    dm.materials.append(mat('Dis', '#f3ece0', .25))
    dm.materials.append(mat('AgizIc', '#5a231f', .7))
    for i, p in enumerate(dm.polygons):
        p.material_index = 0 if i % (g - 1) < 3 else 1
    do = bpy.data.objects.new('Dis', dm)
    puruzsuz(do)
    bagla(do, agiz)
    Y = X[::3]
    boru('AltDudak', [yuzey(x, zl(x) - .020, .0) for x in Y], .034, mat('Dudak', '#b56f60', .5, sss=.1), agiz, [.35, .7, 1, 1.15, 1.2, 1.15, 1, .7, .35])
    boru('UstDudak', [yuzey(x, zu(x) + .012, .0) for x in Y], .024, mat('Dudak', ''), agiz, [.4, .8, 1, 1.05, .9, 1.05, 1, .8, .4])
    # Açık ağız (konuşma): gerektiğinde ölçeği açılır
    acik = bos('AcikAgiz', yuzey(0, -.74, .0))
    kure('Ic', (0, 0, 0), (.17, .06, .10), mat('AgizIc', ''), acik)
    kure('Dis', (0, -.022, .050), (.125, .05, .035), mat('Dis', ''), acik)
    acik.scale = (.001,) * 3

    for o in [k, sac, agiz, acik] + parca + [g[0].parent for g in goz]:
        o.parent = ust
    return dict(kafa=k, sac=sac, kas=parca, goz=goz, agiz=agiz, acik=acik, yuzey=yuzey)


def sac_mat():
    m = mat('Sac', '#6b6764', .75)
    t = m.node_tree
    if len(t.nodes) > 3:
        return m
    N = t.nodes.new
    L = t.links.new
    c = N('ShaderNodeTexCoord')
    p = N('ShaderNodeMapping')
    p.inputs['Scale'].default_value = (4, 34, 13)   # yana taranmış ince teller
    n = N('ShaderNodeTexNoise')
    n.inputs['Scale'].default_value = 1.6
    n.inputs['Detail'].default_value = 4
    a = N('ShaderNodeVertexColor')
    a.layer_name = 'renk'
    ay = N('ShaderNodeSeparateColor')
    def rampa(k, b):
        r = N('ShaderNodeValToRGB')
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .30, .72
        r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*hex3(k), 1), (*hex3(b), 1)
        L(n.outputs[0], r.inputs[0])
        return r
    yan, tepe = rampa('#6d6660', '#c2bcb4'), rampa('#231d1b', '#5d544e')
    x = N('ShaderNodeMix')
    x.data_type = 'RGBA'
    b = N('ShaderNodeBump')
    b.inputs['Strength'].default_value = .5
    b.inputs['Distance'].default_value = .04
    P = t.nodes['Principled BSDF']
    L(c.outputs['Object'], p.inputs[0]); L(p.outputs[0], n.inputs['Vector'])
    L(a.outputs[0], ay.inputs[0]); L(ay.outputs[0], x.inputs[0])
    L(yan.outputs[0], x.inputs[6]); L(tepe.outputs[0], x.inputs[7]); L(x.outputs[2], P.inputs['Base Color'])
    L(n.outputs[0], b.inputs['Height']); L(b.outputs[0], P.inputs['Normal'])
    return m


# ------------------------------------------------------------------ gövde
def kumas(ad, ana, v_renk=None, yaka=None, egim=.36, dip=-3.45):
    """Kumaş. v_renk verilirse göğüste V açıklığı (gömlek), yaka verilirse çevresinde klapa."""
    m = mat(ad, ana, .8)
    if not v_renk:
        return m
    t = m.node_tree
    P = t.nodes['Principled BSDF']
    L = t.links.new

    def mat_(op, a, b):
        n = t.nodes.new('ShaderNodeMath')
        n.operation = op
        for i, q in enumerate((a, b)):
            if isinstance(q, (int, float)):
                n.inputs[i].default_value = q
            elif q is not None:
                L(q, n.inputs[i])
        return n.outputs[0]
    c = t.nodes.new('ShaderNodeTexCoord')
    s = t.nodes.new('ShaderNodeSeparateXYZ')
    L(c.outputs['Object'], s.inputs[0])
    fark = mat_('SUBTRACT', mat_('MULTIPLY', mat_('SUBTRACT', s.outputs[2], dip), egim), mat_('ABSOLUTE', s.outputs[0], None))
    on = mat_('LESS_THAN', s.outputs[1], 0.0)
    son = None
    renk = (*hex3(ana), 1)
    for esik, r in ((-.20, yaka or ana), (0, v_renk)):
        k = mat_('MULTIPLY', mat_('GREATER_THAN', fark, esik), on)
        x = t.nodes.new('ShaderNodeMix')
        x.data_type = 'RGBA'
        L(k, x.inputs[0])
        if son:
            L(son, x.inputs[6])
        else:
            x.inputs[6].default_value = renk
        x.inputs[7].default_value = (*hex3(r), 1)
        son = x.outputs[2]
    L(son, P.inputs['Base Color'])
    return m


def govde_yap(m, ust=None):
    K = kure
    o = kaynastir('Govde', [
        K('g', (0, .15, -2.85), (1.08, .68, .95)), K('g', (0, .12, -3.7), (1.0, .74, 1.1)), silindir('g', (0, .14, -6.4), (0, .12, -3.5), .92, .92, pah=0),
        K('g', (.74, .15, -2.36), (.50, .44, .42)), K('g', (-.74, .15, -2.36), (.50, .44, .42)),
        silindir('g', (0, .16, -2.45), (0, .14, -1.72), .80, .54, pah=0),
    ], .045, 45, m)
    if ust:
        o.parent = ust
    return o


def polo_yaka(m, ust):
    boru('Yaka', [(math.sin(a) * .57, .12 - math.cos(a) * .58, -1.70 - .20 * max(0, math.cos(a))) for a in [math.tau * i / 14 for i in range(14)]], .10, m, ust, kapali=True)
    for s in (1, -1):
        kutu('YakaUc', (s * .23, -.55, -2.02), (.34, .06, .30), m, ust, .03, (-.38, s * .55, s * .18))
    kutu('Pat', (0, -.60, -2.40), (.16, .05, .55), m, ust, .02, (-.14, 0, 0))


def bisiklet_yaka(m, ust):
    boru('Yaka', [(math.sin(a) * .56, .12 - math.cos(a) * .57, -1.72 - .10 * max(0, math.cos(a))) for a in [math.tau * i / 14 for i in range(14)]], .065, m, ust, kapali=True)


def papyon(ust):
    m = mat('Papyon', '#14161f', .4)
    e = bos('Papyon', (0, -.62, -1.80), ust)
    for s in (1, -1):
        silindir('p', (s * .03, 0, 0), (s * .36, 0, 0), .07, .19, m, e, .03)
    kure('p', (0, -.05, 0), (.09, .10, .10), m, e)
    boru('GomlekYaka', [(math.sin(a) * .54, .12 - math.cos(a) * .56, -1.68) for a in [math.tau * i / 14 for i in range(14)]], .085, mat('Beyaz', '#f4f3f0', .7), ust, kapali=True)
    for i in range(2):
        kure('d', (0, -.63 - .03 * i, -2.25 - .33 * i), .035, m, ust)


# ------------------------------------------------------------------ kol ve el
def el_yap(ad, tur='yumruk', yon=1):
    """El +Z yönünde uzar, avuç -Y'ye bakar. yon: başparmağın tarafı."""
    e = bos(ad)
    P = [kure('e', (0, 0, .20), (.19, .10, .23))]

    def parmak(nok, r):
        for a, b in zip(nok, nok[1:]):
            P.append(silindir('e', a, b, r, r * .95, pah=0))
        for n in nok:
            P.append(kure('e', n, r))
    for i, x in enumerate((-.135, -.045, .045, .135)):
        x *= yon
        r = .052
        uz = (.27, .32, .30, .24)[i]
        duz = tur == 'acik' or (tur == 'zafer' and i in (0, 1)) or (tur == 'isaret' and i == 0)
        if duz:
            ac = (x * .5 if tur != 'zafer' else (-.13 if i == 0 else .07) * yon)
            parmak([(x, 0, .36), (x + ac * .6, -.01, .36 + uz * .55), (x + ac, -.02, .36 + uz)], r)
        else:
            parmak([(x, 0, .37), (x, -.13, .42), (x, -.19, .31), (x, -.12, .23)], r + .006)
    if tur in ('acik',):
        parmak([(-.15 * yon, -.02, .14), (-.29 * yon, -.05, .27), (-.33 * yon, -.06, .38)], .056)
    else:
        parmak([(-.15 * yon, -.04, .14), (-.17 * yon, -.17, .27), (-.02 * yon, -.23, .33)], .058)
    P.append(silindir('e', (0, 0, -.12), (0, 0, .15), .115, .13, pah=0))
    kaynastir(ad + 'M', P, .02, 5, mat('El', '#d2956f', .5, sss=.1), e)
    return e


class Kol:
    """Omuz-dirsek-bilek; dirseği kendisi bulur."""

    def __init__(s, yan, ust, el, kol_mat, manset=None, kisa=False, U=1.02, A=.98):
        s.omuz = V((yan * .98, .12, -2.32))
        s.yan, s.U, s.A, s.el = yan, U, A, el
        ten = mat('El', '')
        s.ust = silindir('UstKol', (0, 0, 0), (0, 0, U), .30, .235 if not kisa else .27, kol_mat, ust, .06)
        s.alt = silindir('AltKol', (0, 0, 0), (0, 0, A), .16 if kisa else .225, .125 if kisa else .17, ten if kisa else kol_mat, ust, .03)
        s.dir = kure('Dirsek', (0, 0, 0), .165 if kisa else .235, ten if kisa else kol_mat, ust)
        s.dirU = None
        if kisa:
            s.ust.data.transform(Matrix.Diagonal((1, 1, .62, 1)))
            s.dirU = silindir('UstKolTen', (0, 0, 0), (0, 0, U), .17, .165, ten, ust, 0)
        s.man = silindir('Manset', (0, 0, 0), (0, 0, .13), .185, .185, manset, ust, .02) if manset else None
        el.parent = ust
        el.rotation_mode = 'QUATERNION'

    def git(s, hedef, dirsek=(0, 0, -1), avuc=None, el_yon=None):
        """hedef: bilek noktası. dirsek: dirseğin baktığı yön. avuc: avucun baktığı yön."""
        h = V(hedef)
        d = h - s.omuz
        L = min(d.length, s.U + s.A - .01)
        L = max(L, .3)
        yon = d.normalized()
        h = s.omuz + yon * L
        a = (s.U ** 2 - s.A ** 2 + L * L) / (2 * L)
        yk = math.sqrt(max(0, s.U ** 2 - a * a))
        p = V(dirsek)
        p = (p - yon * p.dot(yon)).normalized()
        e = s.omuz + yon * a + p * yk
        Q = lambda v: v.to_track_quat('Z', 'Y')
        u = (e - s.omuz).normalized()
        f = (h - e).normalized()
        s.ust.rotation_quaternion = Q(u)
        s.ust.location = s.omuz + u * (s.U * (.31 if s.dirU else .5))
        if s.dirU:
            s.dirU.rotation_quaternion = Q(u)
            s.dirU.location = s.omuz + u * s.U * .5
        s.alt.rotation_quaternion = Q(f)
        s.alt.location = (e + h) / 2
        s.dir.location = e
        if s.man:
            s.man.rotation_quaternion = Q(f)
            s.man.location = h - f * .02
        z = V(el_yon).normalized() if el_yon else f
        av = V(avuc or (0, -1, 0))
        y = -(av - z * av.dot(z)).normalized()
        x = y.cross(z)
        s.el.rotation_quaternion = Matrix((x, y, z)).transposed().to_quaternion()
        s.el.location = h


# ------------------------------------------------------------------ karakter
class Baba:
    def __init__(s):
        s.kok = bos('Kok')
        s.gov = bos('Gov', (0, 0, .34), s.kok)
        s.boyun = bos('Boyun', (0, .12, -1.35), s.kok)
        s.bas = bos('Bas', (0, -.12, 1.35), s.boyun)
        s.y = kafa_yap(s.bas)

    def yuz(s, bak=(0, 0), kirp=0, kas=(0, 0), agiz=0, uykulu=.0):
        """bak: göz yönü (x sağ+, z yukarı+), radyan. kirp 0..1. kas: her kaşın yükselmesi. agiz: 0 kapalı, 1 açık."""
        for i, (b, u, a) in enumerate(s.y['goz']):
            b.rotation_euler = (-bak[1], 0, bak[0])
            k = kirp if isinstance(kirp, (int, float)) else kirp[i]
            acik = 1 - max(k, 0)
            # kapaklar X ekseninde döner: ekvator ön tarafta aşağı/yukarı iner
            u.rotation_euler = (-math.radians(19 - uykulu * 14) * acik + math.radians(6) * (1 - acik) - bak[1] * .35 * acik, 0, 0)
            a.rotation_euler = (math.radians(17) * acik - math.radians(4) * (1 - acik), 0, 0)
        for e, d in zip(s.y['kas'], kas):
            e.location = (0, -.012 * d, .11 * d)
        t = max(agiz, 0)
        s.y['acik'].scale = (max(t ** .4, .001),) * 2 + (max(t, .001),) if t > .03 else (.001,) * 3

    def don(s, z=0, x=0, y=0):
        s.boyun.rotation_euler = (x, y, z)


# ------------------------------------------------------------------ sahne
def alan(ad, yer, hedef, guc, boy, renk='#ffffff'):
    l = bpy.data.lights.new(ad, 'AREA')
    l.energy = guc
    l.size = boy
    l.color = hex3(renk)
    o = bpy.data.objects.new(ad, l)
    o.location = yer
    o.rotation_euler = (V(hedef) - V(yer)).to_track_quat('-Z', 'Y').to_euler()
    return bagla(o)


def spot(ad, yer, hedef, guc, aci=40, renk='#ffffff'):
    l = bpy.data.lights.new(ad, 'SPOT')
    l.energy = guc
    l.spot_size = math.radians(aci)
    l.spot_blend = .5
    l.color = hex3(renk)
    o = bpy.data.objects.new(ad, l)
    o.location = yer
    o.rotation_euler = (V(hedef) - V(yer)).to_track_quat('-Z', 'Y').to_euler()
    return bagla(o)


def kamera(yer, hedef, mm=50):
    c = bpy.data.cameras.new('Kam')
    c.lens = mm
    o = bpy.data.objects.new('Kam', c)
    o.location = yer
    o.rotation_euler = (V(hedef) - V(yer)).to_track_quat('-Z', 'Y').to_euler()
    bagla(o)
    bpy.context.scene.camera = o
    return o


def ortam(renk, guc=.5):
    w = bpy.data.worlds.new('W')
    bpy.context.scene.world = w
    w.use_nodes = True
    b = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    b.inputs[0].default_value = (*hex3(renk), 1)
    b.inputs[1].default_value = guc
    return b


def fon(renk, y=3.2, taban=-4.6):
    """Köşesi yuvarlak stüdyo fonu."""
    n = [(-9, taban)] + [(y - 1.6 + 1.6 * math.sin(a), taban + 1.6 - 1.6 * math.cos(a)) for a in [math.pi / 2 * i / 12 for i in range(13)]] + [(y, 12)]
    v = [(x, a, b) for a, b in n for x in (-16, 16)]
    f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(n) - 1)]
    me = bpy.data.meshes.new('Fon')
    me.from_pydata(v, [], f)
    o = bpy.data.objects.new('Fon', me)
    puruzsuz(o)
    me.materials.append(mat('FonM', renk, .9))
    return bagla(o)


def yazi3(metin, yer, boy, m, ebeveyn=None, don=(math.pi / 2, 0, 0), kalin=.02):
    c = bpy.data.curves.new('Yazi', 'FONT')
    c.body = metin
    c.size = boy
    c.extrude = kalin
    c.align_x = c.align_y = 'CENTER'
    try:
        c.font = bpy.data.fonts.load('C:/Windows/Fonts/ariblk.ttf', check_existing=True)
    except RuntimeError:
        pass
    o = bpy.data.objects.new('Yazi', c)
    o.location = yer
    o.rotation_euler = don
    c.materials.append(m)
    return bagla(o, ebeveyn)


def render_ayar(w=960, h=768, ornek=24):
    s = bpy.context.scene
    motorlar = [e.identifier for e in type(s.render).bl_rna.properties['engine'].enum_items]
    s.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in motorlar or not motorlar else motorlar[0]
    s.eevee.taa_render_samples = ornek
    for a, d in (('use_raytracing', False), ('use_shadows', True)):
        if hasattr(s.eevee, a):
            setattr(s.eevee, a, d)
    s.render.resolution_x, s.render.resolution_y = w, h
    s.view_settings.view_transform = 'AgX'
    s.view_settings.look = 'AgX - Medium High Contrast'
    s.render.image_settings.file_format = 'JPEG'
    s.render.image_settings.quality = 95

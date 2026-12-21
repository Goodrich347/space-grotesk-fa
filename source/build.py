import os,sys,re,shutil,copy
from fontTools.ttLib import TTFont, newTable
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.cu2qu import curves_to_quadratic
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools import merge, varLib
from fontTools.designspaceLib import DesignSpaceDocument, AxisDescriptor, SourceDescriptor, InstanceDescriptor
from fontTools.ttLib.removeOverlaps import removeOverlaps
from glyphs import design
import numpy as np
FAMILY='Space Grotesk FA'; PS='SpaceGroteskFA'; VERSION='1.001'
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=f'{HERE}/upstream/SpaceGrotesk[wght].ttf'; B=f'{HERE}/build'; OUT=os.path.join(os.path.dirname(HERE),'fonts')
os.makedirs(B,exist_ok=True)
W=[('Light',300,0),('Regular',400,.28997802734375),('Medium',500,.6500244140625),('SemiBold',600,None),('Bold',700,1)]
D=[design(0),design(1)]
F4=('','.init','.medi','.fina'); F2=('','.fina'); F1=('',)
# ---- char -> (glyph base, forms, FB/FE presentation base)
CH={0x621:('hamza',F1),0x622:('alefmadda',F2),0x623:('alefhz',F2),0x624:('wawhz',F2),0x625:('alefhzb',F2),0x626:('yehhz',F4),
0x627:('alef',F2),0x628:('behd',F4),0x629:('tehm',F2),0x62A:('teh',F4),0x62B:('theh',F4),0x62C:('jeem',F4),0x62D:('hah',F4),0x62E:('khah',F4),
0x62F:('dal',F2),0x630:('thal',F2),0x631:('reh',F2),0x632:('zain',F2),0x633:('seen',F4),0x634:('sheen',F4),0x635:('sad',F4),0x636:('dad',F4),
0x637:('tah',F4),0x638:('zah',F4),0x639:('ain',F4),0x63A:('ghain',F4),0x641:('fehd',F4),0x642:('qafd',F4),0x643:('kafar',F4),0x644:('lam',F4),
0x645:('meem',F4),0x646:('noond',F4),0x647:('heh',F4),0x648:('waw',F2),0x649:('yehmaks',F4),0x64A:('yehdot',F4),
0x67E:('peh',F4),0x686:('cheh',F4),0x698:('jeh',F2),0x6A9:('kaf',F4),0x6AF:('gaf',F4),0x6CC:('yeh',F4),
0x6A4:('veh',F4),0x695:('rehv',F2),0x6B5:('lamv',F4),0x6C6:('wawv',F2),0x6CE:('yehv',F4),0x6C0:('hehhz',F2),0x6D5:('hehae',F2),
0x66E:('beh',F4),0x6A1:('feh',F4),0x6BA:('noonghunna',F4)}
PRES={0x621:0xFE80,0x622:0xFE81,0x623:0xFE83,0x624:0xFE85,0x625:0xFE87,0x626:0xFE89,0x627:0xFE8D,0x628:0xFE8F,0x629:0xFE93,0x62A:0xFE95,0x62B:0xFE99,0x62C:0xFE9D,0x62D:0xFEA1,0x62E:0xFEA5,0x62F:0xFEA9,0x630:0xFEAB,0x631:0xFEAD,0x632:0xFEAF,0x633:0xFEB1,0x634:0xFEB5,0x635:0xFEB9,0x636:0xFEBD,0x637:0xFEC1,0x638:0xFEC5,0x639:0xFEC9,0x63A:0xFECD,0x641:0xFED1,0x642:0xFED5,0x643:0xFED9,0x644:0xFEDD,0x645:0xFEE1,0x646:0xFEE5,0x647:0xFEE9,0x648:0xFEED,0x649:0xFEEF,0x64A:0xFEF1,0x67E:0xFB56,0x686:0xFB7A,0x698:0xFB8A,0x6A9:0xFB8E,0x6AF:0xFB92,0x6CC:0xFBFC,0x6A4:0xFB6A,0x6C0:0xFBA4}
MARKS={0x64B:'fathatan',0x64C:'dammatan',0x64D:'kasratan',0x64E:'fatha',0x64F:'damma',0x650:'kasra',0x651:'shadda',0x652:'sukun',0x653:'madda',0x654:'hamzaabove',0x655:'hamzabelow',0x670:'alefabove'}
def base_forms(o):
    for f in F4: 
        o['yehmaks'+f]=o['yeh'+f] if f in F2 else o['beh'+f]
        o['noonghunna'+f]=o['noon'+f] if f in F2 else o['beh'+f]
    for f in F2:o['hehae'+f]=o['heh'+f]
for o in D: base_forms(o)
nm=lambda n:'fa_'+n.replace('.','_') if n.startswith(('fa.','ar.')) else 'uni_'+n   # internal→font name
cmap={}; order=[]; forms={'.init':[],'.medi':[],'.fina':[]}; bases=[]
def add(n):
    if n not in order: order.append(n)
    return n
for u,(b,fs) in CH.items():
    cmap[u]=add(b); bases.append(b)
    for f in fs[1:]: add(b+f); forms[f].append(b); bases.append(b+f)
    if u in PRES:
        p=PRES[u]
        for i,f in enumerate(('','.fina','.init','.medi') if len(fs)==4 else ('','.fina')[:len(fs)]): cmap[p+i]=b+f
cmap[0xFBE8]='yehmaks.init';cmap[0xFBE9]='yehmaks.medi'
LA=[]
for i,(s,a) in enumerate((('madda','alefmadda'),('hz','alefhz'),('hzb','alefhzb'),('','alef'))):
    for j,f in enumerate(F2): cmap[0xFEF5+2*i+j]=add('lamalef'+s+f); LA.append((a,'lamalef'+s,f))
cmap[0x640]=add('tatweel'); bases.append('tatweel')
for u,m in MARKS.items(): cmap[u]=add(m)
digs='zero one two three four five six seven eight nine'.split()
for i,n in enumerate(digs):
    cmap[0x6F0+i]=add('fa.'+n); cmap[0x660+i]=add('ar.'+n) if i in(4,5,6) else 'fa.'+n
# tabular
for o in D:
    tw=620 if o is D[0] else 640
    for n in ['fa.'+n for n in digs]+['ar.four','ar.five','ar.six']:
        g=copy.copy(o[n]); from engine import xf; d=(tw-g.adv)/2; g.c=[xf(c,1,1,d,0) for c in g.c]; g.adv=tw; o[n+'.tf']=g
tnum=[n for n in order if n.startswith(('fa.','ar.'))]; [add(n+'.tf') for n in tnum]
cmap[0x66A]=add('ar.percent');cmap[0x66B]=add('ar.decimal');cmap[0xFDFC]=add('rial')
LATIN={0x60C:('ar.comma','comma'),0x61B:('ar.semicolon','semicolon'),0x61F:('ar.question','question'),0x66C:('ar.thousands','quoteright')}
for u,(n,_) in LATIN.items(): cmap[u]=add(n)
cmap[0x200E]=cmap[0x200F]=cmap[0x200C]=cmap[0x200D]=None
SPECIAL={0x200C:'zwnj',0x200D:'zwj',0x200E:'lrm',0x200F:'rlm'}
for u,n in SPECIAL.items(): cmap[u]=add(n)
def quad_glyphs():
    """compatible TT glyphs for both masters"""
    res=[{},{}]
    for n in order:
        if n in SPECIAL.values() or n in [x[0] for x in LATIN.values()]: continue
        A,Bm=D[0][n],D[1][n]; assert len(A.c)==len(Bm.c),n
        pens=[TTGlyphPen(None),TTGlyphPen(None)]
        for ca,cb in zip(A.c,Bm.c):
            assert [s[0] for s in ca[1:]]==[s[0] for s in cb[1:]],n
            for p,c in zip(pens,(ca,cb)): p.moveTo(tuple(map(round,c[0])))
            la,lb=ca[0],cb[0]; segs=list(zip(ca[1:],cb[1:]))
            rd=lambda q:(round(q[0]),round(q[1]))
            for k,(sa,sb) in enumerate(segs):
                last=k==len(segs)-1
                if sa[0]=='l':
                    if not(last and rd(sa[1])==rd(ca[0]) and rd(sb[1])==rd(cb[0])):
                        pens[0].lineTo(rd(sa[1])); pens[1].lineTo(rd(sb[1]))
                else:
                    q=curves_to_quadratic([[la,*sa[1:]],[lb,*sb[1:]]],[.7,.7],all_quadratic=True)
                    for p,c in zip(pens,q): p.qCurveTo(*[rd(x) for x in c[1:]])
                la,lb=sa[-1],sb[-1]
            for p in pens:p.closePath()
        for i in(0,1): 
            g=pens[i].glyph(dropImpliedOnCurves=False); res[i][n]=(g,round(D[i][n].adv))
    return res
Q=quad_glyphs()
def bounds(g): 
    g.recalcBounds(None) if not hasattr(g,'xMin') else None
    return g.xMin,g.yMin,g.xMax,g.yMax
# ---- automatic optical kerning for non-connecting right-hand glyphs
RIGHT={}
for k,v in {'REH':['reh','rehv'],'ZAIN':['zain'],'JEH':['jeh'],'WAW':['waw','wawhz','wawv'],'DAL':['dal','thal']}.items():
    RIGHT[k]=v; RIGHT[k+'F']=[x+'.fina' for x in v]
RIGHT['ALEF']=['alef','alefhz','alefmadda','alefhzb']; RIGHT['ALEFF']=[x+'.fina' for x in RIGHT['ALEF']]
LEFT={}
G_={'L_ALEF':['alef'],'L_ALEFM':['alefhz','alefmadda'],'L_BEH':['beh','teh','theh'],'L_BEHB':['behd','peh'],'L_TOOTH':[x+'.init' for x in('beh','teh','theh','noond','yehhz','yehmaks','yehv','noonghunna')],'L_TOOTHB':['behd.init'],'L_TOOTHC':['peh.init','yehdot.init','yeh.init'],
'L_SEEN':['seen','sheen'],'L_SEENI':['seen.init','sheen.init'],'L_SAD':['sad','dad'],'L_SADI':['sad.init','dad.init','tah','tah.init','zah','zah.init'],'L_HAH':['hah','jeem','cheh','khah'],'L_HAHI':[x+'.init' for x in('hah','khah')],'L_HAHIB':['jeem.init','cheh.init'],
'L_AIN':['ain','ghain'],'L_AINI':['ain.init','ghain.init'],'L_FEH':['feh','fehd','veh'],'L_FEHI':['feh.init','fehd.init','veh.init','qafd.init'],'L_QAF':['qafd'],'L_WAW':['waw','wawhz','wawv'],'L_MEEM':['meem'],'L_MEEMI':['meem.init'],
'L_LAM':['lam','lamv'],'L_LAMI':['lam.init','lamv.init'],'L_KAF':['kaf','gaf','kaf.init','gaf.init','kafar.init'],'L_KAFAR':['kafar'],'L_NOON':['noond','noonghunna'],'L_YEH':['yeh','yehdot','yehmaks','yehv','yehhz'],
'L_HEH':['heh','hehae','tehm','hehhz'],'L_HEHI':['heh.init'],'L_DAL':['dal','thal'],'L_REH':['reh','rehv'],'L_ZAIN':['zain'],'L_JEH':['jeh'],'L_LAMALEF':['lamalef','lamalefhz','lamalefmadda']}
def poly(c):
    p=[c[0]]
    for s in c[1:]:
        if s[0]=='l':
            a=p[-1]; n=max(1,int(np.hypot(s[1][0]-a[0],s[1][1]-a[1])/12)); p+=[(a[0]+(s[1][0]-a[0])*i/n,a[1]+(s[1][1]-a[1])*i/n) for i in range(1,n+1)]
        else:
            a=p[-1]
            for i in range(1,13):
                t=i/12;m=1-t;p.append(tuple(m**3*a[k]+3*m*m*t*s[1][k]+3*m*t*t*s[2][k]+t**3*s[3][k] for k in(0,1)))
    return p
import functools
@functools.lru_cache(None)
def prof(g,side):
    ys={}
    for c in g.c:
        for x,y in poly(c):
            k=int(y//12)
            ys[k]=min(ys.get(k,9e9),x) if side=='l' else max(ys.get(k,-9e9),x)
    return ys
def kern(i):
    o=D[i]; out=[]; T=[126,102][i]; 
    for rk,rs in RIGHT.items():
        for lk,ls in G_.items():
            best=9e9
            for rg,lg in ((a,b) for a in rs for b in ls):
                pr=prof(o[rg],'l')
                pl=prof(o[lg],'r'); adv=o[lg].adv
                # euclidean-ish minimal distance with vertical tolerance
                for y,x in pr.items():
                    for yy in range(y-8,y+9):
                        if yy in pl:
                            dy=abs(yy-y)*12; gap=(adv-pl[yy])+x
                            best=min(best,gap+dy*.75)
            k=max(-135,min(110,T-best)) if best<9e8 else -110
            if rk.startswith('ALEF'): k=max(0,k+T*-.42) if lk!='L_AIN' else 0
            if abs(k)<8 :k=0
            out.append((rk,lk,round(k)))
    return out
KERN=[kern(0),kern(1)]
def fea(i):
    o=D[i]; N=nm; L=[]
    L.append('languagesystem DFLT dflt;languagesystem arab dflt;languagesystem arab FAR ;languagesystem arab URD ;languagesystem arab KUR ;')
    al=[m for m in MARKS.values()]
    ab=[m for m in al if not o[m].below]; bl=[m for m in al if o[m].below]
    for m in al:
        x=0
        if m in ab: L.append(f'markClass {N(m)} <anchor 0 {round(-[58,44][i])}> @TOP;')
        else: L.append(f'markClass {N(m)} <anchor 0 {round(o[m].H+[58,44][i])}> @BOT;')
    L.append(f"@MK=[{' '.join(N(m) for m in al)}];")
    for f,t in(('.init','init'),('.medi','medi'),('.fina','fina')):
        L.append(f'feature {t} {{ lookupflag IgnoreMarks; '+' '.join(f'sub {N(b)} by {N(b+f)};' for b in forms[f])+f'}} {t};')
    L.append('feature rlig { lookupflag IgnoreMarks; '+' '.join(f"sub {N('lam.init' if f=='' else 'lam.medi')} {N(a+'.fina')} by {N(l+f)};" for a,l,f in LA)+'} rlig;')
    L.append('feature tnum { '+' '.join(f'sub {N(n)} by {N(n+".tf")};' for n in tnum)+'} tnum;')
    # kern
    K=[]
    for k,v in list(RIGHT.items())+list(G_.items()): K.append(f"@{k}=[{' '.join(N(x) for x in v)}];")
    keep=[(a[0],a[1],KERN[i][j][2]) for j,a in enumerate(KERN[0]) if KERN[0][j][2] or KERN[1][j][2]]
    # heh before a zero-width non-joiner (چهره‌پرداز). HarfBuzz skips the ZWNJ and matches the
    # letter after it; engines that keep the ZWNJ match the second rule. Never both.
    hk=[34,30][i]; heh=['heh','hehae','hehhz','tehm']
    K.append(f"@HEH=[{' '.join(N(x+f) for x in heh for f in F2)}];")
    keep+=[('HEH',k,hk) for k in G_]
    zw=f"pos @HEH [{N('zwnj')}] <{hk} 0 {hk} 0>;"
    L+=K; L.append('feature kern { lookupflag IgnoreMarks; '+' '.join(f'pos @{a} @{b} <{k} 0 {k} 0>;' for a,b,k in keep)+zw+'} kern;')
    P=['feature mark {']
    for b in dict.fromkeys(bases):
        g=o[b]; P.append(f"pos base {N(b)} <anchor {round(g.a['top'][0])} {round(g.a['top'][1])}> mark @TOP <anchor {round(g.a['bottom'][0])} {round(g.a['bottom'][1])}> mark @BOT;")
    for a,l,f in LA:
        g=o[l+f]; lx=o['lamalef'+f].adv-(110 if f=='' else 104); b=g.a['bottom']; t=g.a['top']
        P.append(f"pos ligature {N(l+f)} <anchor {round(lx)} 700> mark @TOP <anchor {round(lx)} 0> mark @BOT ligComponent <anchor {round(t[0])} {round(t[1])}> mark @TOP <anchor {round(b[0]) if l=='lamalefhzb' else round(g.adv*.35)} {round(b[1])}> mark @BOT;")
    P.append('} mark;')
    P.append('feature mkmk {')
    g_=[30,24][i]
    P.append('lookup MT { lookupflag UseMarkFilteringSet ['+' '.join(map(N,ab))+'];'+' '.join(f"pos mark {N(m)} <anchor 0 {round(o[m].H-[58,44][i]+g_)}> mark @TOP;" for m in ab)+'} MT;')
    P.append('lookup MB { lookupflag UseMarkFilteringSet ['+' '.join(map(N,bl))+'];'+' '.join(f"pos mark {N(m)} <anchor 0 {round([58,44][i]-g_)}> mark @BOT;" for m in bl)+'} MB;')
    P.append('} mkmk;'); L+=P
    L.append('table GDEF { GlyphClassDef ['+' '.join(N(b) for b in dict.fromkeys(bases))+'],['+' '.join(N(l+f) for a,l,f in LA)+'],@MK,; } GDEF;')
    return '\n'.join(L)
def latin_master(i):
    f=instantiateVariableFont(TTFont(SRC),{'wght':[300,700][i]}); 
    for t in('STAT','DSIG'): 
        if t in f: del f[t]
    return f
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.pointPen import *
from fontTools.pens.reverseContourPen import ReverseContourPen
def make_master(i):
    lat=latin_master(i); lp=f'{B}/lat{i}.ttf'; lat.save(lp); lat=TTFont(lp)
    gs=lat.getGlyphSet(); cm=lat.getBestCmap()
    gl={'.notdef':TTGlyphPen(None).glyph()}; mt={'.notdef':(500,0)}
    for n in order:
        if n in SPECIAL.values(): gl[nm(n)]=TTGlyphPen(None).glyph(); mt[nm(n)]=(0,0); continue
        if n in Q[i]: g,a=Q[i][n]; gl[nm(n)]=g; mt[nm(n)]=(a,0); continue
    for u,(n,s) in LATIN.items():
        src=cm[{'comma':0x2c,'semicolon':0x3b,'question':0x3f,'quoteright':0x2019}[s]]
        adv=lat['hmtx'][src][0]; from fontTools.pens.recordingPen import DecomposingRecordingPen
        rec=DecomposingRecordingPen(gs); gs[src].draw(rec)
        from fontTools.pens.boundsPen import BoundsPen
        bp=BoundsPen(gs); gs[src].draw(bp); b=bp.bounds
        p=TTGlyphPen(None)
        if s=='question': rec.replay(TransformPen(ReverseContourPen(p),(-1,0,0,1,adv,0)))
        elif s=='quoteright': rec.replay(p)
        else:   # rotate 180°, sit on the baseline
            H=(b[3] if s=='semicolon' else b[3])-14
            rec.replay(TransformPen(p,(-1,0,0,-1,adv,H)))
        gl[nm(n)]=p.glyph(); mt[nm(n)]=(adv,0)
    go=['.notdef']+[nm(n) for n in order]
    fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(go); fb.setupCharacterMap({u:nm(n) for u,n in cmap.items()})
    fb.setupGlyf(gl); 
    gt=fb.font['glyf']
    fb.setupHorizontalMetrics({g:(mt[g][0],getattr(gt[g],'xMin',0) or 0) for g in go})
    fb.setupHorizontalHeader(ascent=984,descent=-292); fb.setupOS2(); fb.setupPost(); fb.setupNameTable({'familyName':'x','styleName':'y'})
    addOpenTypeFeaturesFromString(fb.font,fea(i)); ap=f'{B}/ar{i}.ttf'; fb.save(ap)
    # merge: Latin first so its OS/2, head, gasp… win
    f=merge.Merger().merge([lp,ap])
    for t in ('OS/2','hhea','gasp','prep','head'):
        if t in lat: 
            keep=copy.deepcopy(lat[t]); 
            if t=='head': keep.indexToLocFormat=f['head'].indexToLocFormat
            f[t]=keep
    o=f['OS/2']; o.usWinAscent=1150; o.usWinDescent=420; o.recalcUnicodeRanges(f); o.ulCodePageRange1|=1<<6; o.achVendID='SGFA'
    f['post'].formatType=2.0; f['post'].extraNames=[]; f['post'].mapping={}
    f['name'].names=[]
    for t in('GSUB','GPOS'):
        T=f[t].table; fr=T.FeatureList.FeatureRecord
        o_=sorted(range(len(fr)),key=lambda k:(fr[k].FeatureTag,k)); mp={k:n for n,k in enumerate(o_)}
        T.FeatureList.FeatureRecord=[fr[k] for k in o_]
        T.ScriptList.ScriptRecord.sort(key=lambda r:r.ScriptTag)
        for r in T.ScriptList.ScriptRecord:
            r.Script.LangSysRecord.sort(key=lambda l:l.LangSysTag)
            for ls in [r.Script.DefaultLangSys]+[l.LangSys for l in r.Script.LangSysRecord]:
                if ls:
                    ls.FeatureIndex=sorted(mp[k] for k in ls.FeatureIndex)
                    if ls.ReqFeatureIndex!=0xFFFF: ls.ReqFeatureIndex=mp[ls.ReqFeatureIndex]
    f.save(f'{B}/master{i}.ttf'); return f
def names(f,style,wght,var=False):
    n=f['name']; n.names=[] if not var else [x for x in n.names if x.nameID>255]
    rib=style in('Regular','Bold'); s=lambda i,t:n.setName(t,i,3,1,0x409)
    fam=FAMILY if rib else f'{FAMILY} {style}'
    s(0,'Copyright 2020 The Space Grotesk Project Authors (https://github.com/floriankarsten/space-grotesk). Persian/Arabic extension 2026.')
    s(1,fam); s(2,style if rib else 'Regular'); s(3,f'{VERSION};SGFA;{PS}-{"VF" if var else style}')
    s(4,f'{FAMILY} {style}'); s(5,f'Version {VERSION}'); s(6,f'{PS}-{style}')
    s(9,'Florian Karsten (Latin)'); s(10,'Persian/Arabic companion to Space Grotesk. Unofficial derivative; Latin glyphs are unmodified Space Grotesk.')
    s(13,'This Font Software is licensed under the SIL Open Font License, Version 1.1.'); s(14,'https://openfontlicense.org')
    if not rib or var: s(16,FAMILY); s(17,style)
    o=f['OS/2']; o.usWeightClass=wght; o.fsSelection=(o.fsSelection&~0x61)|(0x20 if style=='Bold' else 0x40 if style=='Regular' or not rib else 0)|0x80
    f['head'].macStyle=1 if style=='Bold' else 0; f['head'].fontRevision=float(VERSION)
if __name__=='__main__':
    for i in(0,1): make_master(i)
    ds=DesignSpaceDocument(); a=AxisDescriptor(tag='wght',name='Weight',minimum=300,default=300,maximum=700,map=[(300,0),(400,289.98),(500,650.02),(700,1000)]); ds.addAxis(a)
    for i in(0,1): ds.addSource(SourceDescriptor(path=f'{B}/master{i}.ttf',name=f'm{i}',location={'Weight':i*1000},familyName=FAMILY,styleName=['Light','Bold'][i]))
    for st,w,_ in W: ds.addInstance(InstanceDescriptor(familyName=FAMILY,styleName=st,postScriptFontName=f'{PS}-{st}',location={'Weight':a.map_forward(w)}))
    vf,_,_=varLib.build(ds)
    names(vf,'Light',300,True)
    from fontTools.otlLib.builder import buildStatTable
    buildStatTable(vf,[dict(tag='wght',name='Weight',values=[dict(value=w,name=st,flags=0x2 if w==400 else 0) for st,w,_ in W])])
    for g in vf['glyf'].glyphs.values():
        pass
    shutil.rmtree(OUT,ignore_errors=True); [os.makedirs(f'{OUT}/{d}') for d in('ttf','variable','webfonts')]
    from fontTools.ttLib.tables import _g_l_y_f as G
    for n in vf.getGlyphOrder():
        g=vf['glyf'][n]
        if g.numberOfContours>0: g.flags[0]|=0x40  # overlap flag
    vp=f'{OUT}/variable/{PS}[wght].ttf'; vf.save(vp)
    for st,w,_ in W:
        f=instantiateVariableFont(TTFont(vp),{'wght':w}); 
        if 'STAT' in f: del f['STAT']
        removeOverlaps(f,[nm(n) for n in order if nm(n) in f['glyf'].glyphs and f['glyf'][nm(n)].numberOfContours>0])
        names(f,st,w); f.save(f'{OUT}/ttf/{PS}-{st}.ttf')
        f.flavor='woff2'; f.save(f'{OUT}/webfonts/{PS}-{st}.woff2')
    f=TTFont(vp); f.flavor='woff2'; f.save(f'{OUT}/webfonts/{PS}[wght].woff2')
    shutil.copy(f'{HERE}/../OFL.txt',OUT+'/OFL.txt')
    print('glyphs',len(f.getGlyphOrder()),'arabic',len(order))

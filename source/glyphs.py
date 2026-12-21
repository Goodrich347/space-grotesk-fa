from engine import *
E_=8 # join overlap
class G:
    def __init__(s,adv=0): s.adv=adv; s.c=[]; s.a={}; s.comp=[]
    def copy(s):
        g=G(s.adv); g.c=list(s.c); g.a=dict(s.a); return g
def design(t):
    """t=0 light(300) … t=1 bold(700). returns {name:G}"""
    L=lambda a,b:a+(b-a)*t
    v,h=L(60,118),L(54,102); hb=h/2; V=v/2
    A=700; TH=L(352,368); D=-200; Db=D+hb; Dd=-284+hb
    SB=L(78,62); SR=L(58,46); r1=L(92,104); RB=L(150,165)
    d1,d2=L(104,154),L(98,134); dg=L(26,17); GAP=L(58,44)
    out={}
    def S(g,nodes,closed=False,c0='b',c1='b',v_=None,h_=None,k=K): g.c+=stroke(nodes,v_ or v,h_ or h,closed,c0,c1,k)
    def base(g,x0,x1): S(g,[(x0,hb),(x1,hb)])
    def exit_(g,x): base(g,-E_,x)
    def entry(g,x): base(g,x,g.adv+E_)
    def ring(g,xl,xr,yb,yt,r=None): 
        r=r or min((xr-xl)/2,(yt-yb)/2)*.94
        S(g,[(xl,yt,r),(xr,yt,r),(xr,yb,r),(xl,yb,r)],True)
    def vt(p,q):
        import math
        dx,dy=q[0]-p[0],q[1]-p[1]; return math.hypot(V*dy,hb*dx)/abs(dx)
    def an(g,x,top,bot=0,xb=None):
        g.a['top']=(x,top); g.a['bottom']=(xb if xb is not None else x,bot)
    def reg(n,g): out[n]=g; return g
    # ---------- alef
    g=reg('alef',G(2*SB+v)); S(g,[(SB+V,A),(SB+V,0)]); an(g,SB+V,A)
    g=reg('alef.fina',G(SB+v+L(96,92))); x=SB+V
    S(g,[(x,A),(x,hb,r1),(g.adv+E_,hb)]); an(g,x,A)
    # ---------- beh family (dotless)
    def tooth(g,x,top=None,r=None,xe=-E_): S(g,[(x,top or TH),(x,hb,r or r1),(xe,hb)])
    def st_(g,x): S(g,[(x,TH*.8),(x,0)])
    W=L(800,824); xl,xr=SR+V,W-SB-V
    g=reg('beh',G(W)); S(g,[(xr,TH),(xr,hb,RB),(xl,hb,RB),(xl,TH)]); an(g,W/2,TH-L(40,20),0)
    g=reg('beh.fina',G(W+L(60,50))); S(g,[(xr,TH),(xr,hb,r1),(xl,hb,RB),(xl,TH)]); entry(g,xr-r1); st_(g,xr); an(g,(xl+xr)/2,TH-L(40,20))
    g=reg('beh.init',G(L(268,298))); x=g.adv-SB-V; tooth(g,x); an(g,x-L(4,0),TH)
    g=reg('beh.medi',G(L(272,320))); x=g.adv-L(112,124); tooth(g,x); st_(g,x); base(g,-E_,g.adv+E_); an(g,x-L(6,18),TH)
    # ---------- noon bowl
    BW=L(420,436)
    def bowl(g,xr,top,w=None,lt=None,bot=None): 
        w=w or BW; S(g,[(xr,top),(xr,bot or Db,RB),(xr-w,bot or Db,RB),(xr-w,lt or L(150,160))])
    g=reg('noon',G(SR+v+BW+SB)); bowl(g,SR+V+BW,TH); an(g,SR+V+BW/2,L(226,236),D)
    g=reg('noon.fina',G(SR+v+BW+L(100,90))); bowl(g,SR+V+BW,TH); entry(g,SR+V+BW); an(g,SR+V+BW/2,L(226,236),D)
    # ---------- seen
    sp=L(176,204); rs=L(76,84)
    def teeth(g,x): # two right teeth, baseline to x (third stem)
        for i in(1,2): S(g,[(x+sp*i,TH),(x+sp*i,hb,rs),(x+sp*(i-1),hb)])
        st_(g,x+sp); base(g,x,x+2*sp-rs)
    g=reg('seen',G(SR+v+BW+2*sp+SB)); x=SR+V+BW; bowl(g,x,TH); teeth(g,x); an(g,x+sp,TH,0)
    g=reg('seen.fina',G(x+2*sp+L(130,120))); bowl(g,x,TH); teeth(g,x); st_(g,x+2*sp); entry(g,x+2*sp-rs); an(g,x+sp,TH,0)
    x=L(120,126)
    g=reg('seen.init',G(x+2*sp+V+SB)); tooth(g,x,r=rs); base(g,-E_,x); st_(g,x); teeth(g,x); an(g,x+sp,TH)
    g=reg('seen.medi',G(x+2*sp+L(118,118))); tooth(g,x,r=rs); base(g,-E_,x); st_(g,x); teeth(g,x); st_(g,x+2*sp); entry(g,x+2*sp-rs); an(g,x+sp,TH)
    # ---------- sad / tah loop
    LT=L(420,436)-hb; LW=L(440,470)
    def loop(g,x): S(g,[(x,hb),(x+L(170,190),LT,(L(110,100),L(80,80))),(x+LW,LT,L(150,150)),(x+LW,hb,L(150,150)),(x,hb)])
    g=reg('sad',G(SR+v+BW+LW+V+SR)); x=SR+V+BW; bowl(g,x,TH-L(40,40)); loop(g,x); an(g,x+LW*.62,LT+hb)
    g=reg('sad.fina',G(x+LW+L(100,96))); bowl(g,x,TH-L(40,40)); loop(g,x); entry(g,x+LW-160); an(g,x+LW*.62,LT+hb)
    x=L(124,132)
    g=reg('sad.init',G(x+LW+V+SR)); tooth(g,x,TH-L(40,40),rs); base(g,-E_,x); st_(g,x); loop(g,x); an(g,x+LW*.62,LT+hb)
    g=reg('sad.medi',G(x+LW+L(100,96))); tooth(g,x,TH-L(40,40),rs); base(g,-E_,x); st_(g,x); loop(g,x); entry(g,x+LW-160); an(g,x+LW*.62,LT+hb)
    for f in('','.fina','.init','.medi'):
        j=f in('.init','.medi'); e=f in('.fina','.medi')
        x=L(110,120) if j else L(150,160)
        g=reg('tah'+f,G(x+LW+(L(100,96) if e else V+SR)))
        S(g,[(x,A),(x,hb)]); base(g,-E_ if j else SR,x); loop(g,x)
        if e: entry(g,x+LW-160)
        an(g,x+LW*.62,LT+hb)
    # ---------- hah
    HT=L(436,452)-hb; HW=L(500,512)
    def hahC(g,xl,xr): 
        S(g,[(xl+L(28,24),HT),(xr+V,HT)])
        S(g,[(xr+V,HT),(xl,L(120,96),(L(230,215),L(140,130))),(xl,Dd,L(190,195)),(xr+V-L(4,4),Dd)],c0='v') if 0 else S(g,[(xr+V,HT+hb-vt((xl,L(120,96)),(xr+V,HT))),(xl,L(112,92),(L(230,215),L(140,130))),(xl,Dd,L(190,195)),(xr+V-L(4,4),Dd)],c0='v')
    g=reg('hah',G(SR+v+HW+L(56,46))); hahC(g,SR+V,SR+V+HW); an(g,SR+V+HW/2,HT+hb,L(30,24),SR+V+HW/2+L(22,16))
    g=reg('hah.fina',G(SR+V+HW+L(120,120))); x=SR+V+HW; hahC(g,SR+V,x); S(g,[(x,HT),(x,hb,L(80,84)),(g.adv+E_,hb)]); an(g,SR+V+HW/2,HT+hb,L(30,24),SR+V+HW/2+L(6,0))
    def hahI(g,xl,xr): S(g,[(xl,HT),(xl+L(190,190),HT,(L(80,80),L(110,110))),(xr,vt((xl+L(190,190),HT),(xr,hb)))],c1='v')
    x1=L(560,580)
    g=reg('hah.init',G(x1+L(52,44))); hahI(g,SR+L(10,10),x1); exit_(g,x1); an(g,L(230,240),HT+hb,0,L(290,300))
    g=reg('hah.medi',G(x1+L(40,40))); hahI(g,SR+L(10,10),x1-L(20,10)); base(g,-E_,g.adv+E_); an(g,L(230,240),HT+hb,0,L(290,300))
    # ---------- ain
    AT=L(462,478)-hb; AM=L(158,150); AW=L(440,452)
    g=reg('ain',G(SR+v+AW+L(50,40))); xl=SR+V; xh=xl+L(96,92); rr=(AT-AM)*.46
    S(g,[(xh+L(262,274),AT),(xh,AT,rr),(xh,AM,rr),(xh+L(300,312),AM)])
    S(g,[(xh+L(300,312),AM),(xl,AM,(L(180,180),L(170,160))),(xl,Dd,L(180,180)),(xl+AW+V,Dd)]); an(g,xh+L(130,140),AT+hb,Dd-hb)
    AT2=L(440,456)-hb; rr=(AT2-hb)*.47
    g=reg('ain.init',G(L(440,460))); xh=L(132,146); xe=g.adv-L(48,40)
    S(g,[(xe-L(34,28),AT2),(xh,AT2,rr),(xh,hb,rr),(xe,hb)]); exit_(g,xe-60); an(g,xh+L(110,120),AT2+hb)
    AT3=L(424,440)-hb
    def tri(g,xc,w): S(g,[(xc-w/2,AT3,(L(70,64),L(84,76))),(xc+w/2,AT3,(L(84,76),L(70,64))),(xc,hb-L(10,10),L(40,40))],True)
    aw=L(356,392)
    g=reg('ain.medi',G(aw+L(80,90))); tri(g,g.adv/2,aw); base(g,-E_,g.adv+E_); an(g,g.adv/2,AT3+hb)
    g=reg('ain.fina',G(SR+v+AW+L(70,64))); xl=SR+V; xc=xl+L(256,264); tri(g,xc,aw)
    S(g,[(g.adv+E_,hb),(xl,hb,(L(190,190),L(130,130))),(xl,Dd,L(150,150)),(xl+AW,Dd)]); an(g,xc,AT3+hb,Dd-hb)
    # ---------- feh qaf waw meem
    RW=L(262,290); FT=L(516,530)-hb; FB=L(212,200)
    g=reg('feh',G(W)); xl,xr=SR+V,W-SB+L(10,8)-V; ring(g,xr-RW,xr,FB,FT)
    S(g,[(xr,(FB+FT)/2),(xr,hb,RB),(xl,hb,RB),(xl,TH-L(30,30))]); an(g,xr-RW/2,FT+hb)
    g=reg('feh.init',G(RW+v+L(116,104))); xr=g.adv-SB+L(10,8)-V; ring(g,xr-RW,xr,FB,FT)
    S(g,[(xr,(FB+FT)/2),(xr,hb,r1),(-E_,hb)]); an(g,xr-RW/2,FT+hb)
    RT=L(450,466)-hb
    g=reg('feh.medi',G(RW+L(160,180))); xc=g.adv/2; ring(g,xc-RW/2,xc+RW/2,hb,RT); base(g,-E_,g.adv+E_); an(g,xc,RT+hb)
    g=reg('feh.fina',G(W+L(30,20))); xc=W-L(210,214); xl=SR+V; ring(g,xc-RW/2,xc+RW/2,hb,RT)
    S(g,[(g.adv+E_,hb),(xl,hb,RB),(xl,TH-L(30,30))]); an(g,xc,RT+hb)
    QT=L(480,494)-hb; QB=L(158,146)
    g=reg('qaf',G(SR+v+BW+SB)); x=SR+V+BW; ring(g,x-RW,x,QB,QT); bowl(g,x,(QB+QT)/2); an(g,x-RW/2,QT+hb,D)
    g=reg('qaf.fina',G(x+L(100,96))); ring(g,x-RW,x,hb,RT); bowl(g,x,(hb+RT)/2,lt=L(110,120)); entry(g,x); an(g,x-RW/2,RT+hb,D)
    rh=L(92,96); 
    WT=L(486,500)-hb; WB=hb+L(24,14)
    xl=SR+V
    g=reg('waw',G(xl+RW+SB-L(6,4)+V)); x=xl+RW; ring(g,xl,x,WB,WT); S(g,[(x,(WB+WT)/2),(x,Db,rh),(L(34,20),Db)]); an(g,xl+RW/2,WT+hb,D)
    g=reg('waw.fina',G(x+L(100,96))); ring(g,xl,x,hb,RT); S(g,[(x,(hb+RT)/2),(x,Db,rh),(L(34,20),Db)]); entry(g,x); an(g,xl+RW/2,RT+hb,D)
    MW=L(262,284); MT=L(418,436)-hb
    xt=L(70,60)+V
    def mtail(g,x): S(g,[(x,hb),(xt,hb,L(92,100)),(xt,L(-232,-232))])
    g=reg('meem',G(xt+L(110,120)+MW+V+SR)); x=xt+L(110,120); ring(g,x,x+MW,hb,MT); mtail(g,x+MW/2); an(g,x+MW/2,MT+hb,0)
    g=reg('meem.fina',G(x+MW+L(104,96))); ring(g,x,x+MW,hb,MT); mtail(g,x+MW/2); entry(g,x+MW/2); an(g,x+MW/2,MT+hb,0)
    x=L(96,104)
    g=reg('meem.init',G(x+MW+V+SR)); ring(g,x,x+MW,hb,MT); exit_(g,x+MW/2); an(g,x+MW/2,MT+hb)
    g=reg('meem.medi',G(x+MW+L(96,104))); ring(g,x,x+MW,hb,MT); base(g,-E_,g.adv+E_); an(g,x+MW/2,MT+hb)
    # ---------- lam
    LB=L(372,392)
    g=reg('lam',G(SR+v+LB+SB)); x=SR+V+LB; bowl(g,x,A,LB); an(g,SR+V+LB/2-L(10,10),L(300,310),D)
    g=reg('lam.fina',G(x+L(100,96))); bowl(g,x,A,LB); entry(g,x); an(g,SR+V+LB/2-L(10,10),L(300,310),D)
    g=reg('lam.init',G(L(262,280))); x=g.adv-SB-V; tooth(g,x,A); an(g,x,A)
    g=reg('lam.medi',G(L(250,272))); x=g.adv-L(104,108); tooth(g,x,A); st_(g,x); base(g,-E_,g.adv+E_); an(g,x,A)
    # ---------- kaf / gaf
    def kaf(g,xr,xe,gaf,r=None,left=None):
        nk=(xr-L(296,296),L(476,480)); tp=(xr+V+L(4,0),L(690,694)) 
        S(g,[tp,(nk[0],nk[1],L(40,56)),(xr,L(286,282),(L(120,120),L(110,100))),(xr,hb,r or L(130,130)),(xe,hb)] if left is None else
            [tp,(nk[0],nk[1],L(40,56)),(xr,L(286,282),(L(120,120),L(110,100))),(xr,hb,r or L(130,130)),(xe,hb,RB),(xe,left)],c0='v')
        if gaf:
            o=L(136,164); dx,dy=tp[0]-nk[0],tp[1]-nk[1]; q=L(.12,.12)
            S(g,[(nk[0]+dx*q,nk[1]+dy*q+o),(tp[0],tp[1]+o)],c0='v',c1='v')
        an(g,xr-L(110,110),tp[1]+(L(136,164) if gaf else 0)+hb*.8)
    for nm,gf in(('kaf',0),('gaf',1)):
        KW=L(804,824)
        g=reg(nm,G(KW)); kaf(g,KW-SR-V-L(6,4),SR+V,gf,left=TH-L(20,20)); g.a['bottom']=(KW/2,0)
        g=reg(nm+'.fina',G(KW+L(44,44))); kaf(g,KW-SR-V-L(6,4),SR+V,gf,L(110,110),TH-L(20,20)); entry(g,KW-SR-V-L(110,110)); g.a['bottom']=(KW/2,0)
        g=reg(nm+'.init',G(L(450,470))); kaf(g,g.adv-SR-V-L(6,4),-E_,gf); 
        g=reg(nm+'.medi',G(L(474,494))); x=g.adv-SR-V-L(40,40); kaf(g,x,-E_,gf,L(110,110)); entry(g,x-L(110,110))
    # arabic kaf ك
    def smallkaf(g,x,y):
        w,hh=L(48,76),L(44,68); s=L(150,156)
        S(g,[(x+s*.5,y+L(96,104)),(x-s*.5,y+L(96,104),L(44,50)),(x-s*.5,y,1)][:0] or [(x+s*.46,y+L(176,196)),(x-s*.5,y+L(176,196),L(44,48)),(x-s*.5,y+L(88,98),L(44,48)),(x+s*.5,y+L(88,98),L(44,48)),(x+s*.5,y,L(44,48)),(x-s*.6,y)],v_=w,h_=hh)
    KA=L(690,720); xl,xr=SR+V,KA-SB-V
    g=reg('kafar',G(KA)); S(g,[(xr,A),(xr,hb,RB),(xl,hb,RB),(xl,TH-20)]); smallkaf(g,(xl+xr)/2+L(6,0),L(232,236)); an(g,(xl+xr)/2,L(480,500))
    g=reg('kafar.fina',G(KA+L(40,40))); S(g,[(xr,A),(xr,hb,r1),(xl,hb,RB),(xl,TH-20)]); entry(g,xr-r1); st_(g,xr); smallkaf(g,(xl+xr)/2+L(6,0),L(232,236)); an(g,(xl+xr)/2,L(480,500))
    # ---------- dal reh
    g=reg('dal',G(L(414,440))); xr=g.adv-L(56,46)-V
    S(g,[(xr-L(170,170),L(452,468)),(xr,L(236,232),(L(120,110),L(100,90))),(xr,hb,L(120,120)),(L(44,36),hb)],c0='h'); an(g,xr-L(120,120),L(452,468))
    g=reg('dal.fina',G(L(440,464))); xr=g.adv-L(128,124)
    S(g,[(xr-L(140,140),L(452,468)),(xr,L(196,204),(L(120,110),L(90,90))),(xr,0)],c0='h')
    S(g,[(xr,L(130,130)),(xr,hb,L(66,70)),(L(44,36),hb)]); base(g,L(44,36),xr); entry(g,xr-60); an(g,xr-L(100,100),L(452,468))
    rl=L(26,14); RX=L(236,248)
    g=reg('reh',G(RX+V+SB)); S(g,[(RX,L(318,332)),(RX,Db,rh),(rl,Db)]); an(g,RX-L(8,6),L(318,332),D)
    g=reg('reh.fina',G(RX+L(104,100))); S(g,[(RX,L(236,256)),(RX,Db,rh),(rl,Db)]); entry(g,RX); an(g,RX-L(8,6),L(236,256),D)
    # ---------- heh
    HW2=L(334,352); HTp=L(452,466)-hb
    g=reg('heh',G(2*SR+v+HW2)); ring(g,SR+V,SR+V+HW2,hb,HTp,L(158,160)); an(g,g.adv/2,HTp+hb)
    g=reg('heh.init',G(L(110,96)+L(410,452)+V+SR)); xl=L(110,96); xr=xl+L(410,452); HI=L(466,480)-hb
    xm=xl+L(212,240)
    ring(g,xl,xm,hb,L(330,344)-hb,L(104,100))
    S(g,[(xl+L(70,70),L(540,556)),(xr,L(262,262),(L(230,230),L(110,110))),(xr,hb,L(150,150)),(-E_,hb)],c0='h'); xm=xl+L(150,160); HI=L(520,540)-hb
    an(g,xm,HI+hb)
    g=reg('heh.medi',G(L(292,312)+L(130,140))); xc=g.adv/2; w=L(292,312)
    ring(g,xc-w/2,xc+w/2,hb,L(420,440)-hb); w2=w-L(24,16); ring(g,xc-w2/2,xc+w2/2,L(-216,-236)+hb,hb); base(g,-E_,g.adv+E_); an(g,xc,L(420,440),L(-216,-236))
    def hehf(g,xr):
        xl=SR+V; S(g,[(xr,L(470,486)),(xr,hb,L(70,72)),(g.adv+E_,hb)])
        S(g,[(xr,L(440,440)-hb),(xl,L(320,330),(L(180,180),L(130,120))),(xl,hb,L(140,140)),(xr+60,hb)],c0='v'); an(g,(xl+xr)/2,L(470,486))
    g=reg('heh.fina',G(SR+v+L(290,306)+L(100,96))); hehf(g,SR+V+L(290,306))
    # ---------- yeh
    YW=L(470,484); YT=L(392,412)-hb; YM=L(128,116)
    g=reg('yeh',G(SR+v+YW+L(56,46))); xl=SR+V; xr=xl+YW; xm=xr-L(256,264); rr=(YT-YM)*.48
    S(g,[(xr-L(4,0),YT),(xm,YT,rr),(xm,YM,rr),(xr,YM,L(120,112)),(xr,Db,L(140,134)),(xl,Db,RB),(xl,L(120,130))]); an(g,xm+L(110,110),YT+hb,D,(xl+xr)/2)
    YB=-218+hb
    g=reg('yeh.fina',G(xr+L(74,70))); base(g,xr-L(218,236),g.adv+E_); S(g,[(xr,hb),(xr,YB,L(116,112)),(xl,YB,L(130,130)),(xl,L(130,140))]); an(g,xr-L(110,110),h+L(60,60),-218,(xl+xr)/2)
    # ---------- lam-alef
    g=reg('lamalef',G(L(560,590))); a0=L(56,44)+V; b0=g.adv-SB-V+L(8,8)
    S(g,[(a0,A),(b0-L(40,40),hb,L(66,74)),(a0+L(60,60),hb,L(66,74)),(b0,A)],c0='h',c1='h'); an(g,a0+L(14,10),A); g.a['alef']=(a0+L(14,10),A); g.a['bottom']=(g.adv/2,0)
    g=reg('lamalef.fina',G(L(520,548))); x=g.adv-L(104,104)
    S(g,[(a0,A),(x-L(110,110),hb,(L(130,130),L(90,90))),(g.adv+E_,hb)],c0='h'); S(g,[(x,A),(x,hb)])
    base(g,a0+L(30,20),x); an(g,a0+L(14,10),A); g.a['alef']=(a0+L(14,10),A); g.a['bottom']=(g.adv/2,0)
    # ---------- hamza
    def hz(g,xl,yb,s,w,hh):
        r=L(74,78)*s; S(g,[(xl+L(176,186)*s,yb+L(208,226)*s),(xl,yb+L(208,226)*s,r),(xl,yb,r) ,(xl+L(216,226)*s,yb)],v_=w,h_=hh)
        S(g,[(xl-L(50,56)*s,yb),(xl+L(216,226)*s,yb)],v_=w,h_=hh)
    g=reg('hamza',G(L(400,424))); hz(g,L(112,124),L(60,60)+hb,1.06,v,h); an(g,g.adv/2,L(390,410))
    g=reg('tatweel',G(L(220,220))); base(g,-E_,g.adv+E_); an(g,110,h)
    # ---------- dots & marks (origin at x=0; y0 = attachment)
    mv,mh=L(44,72),L(40,62)
    def mark(n,below=False): g=G(0); reg(n,g); return g
    def dots(kind):
        g=mark('_'+kind); p=d2+dg
        if kind[0]=='1': g.c=[circle(0,d1/2,d1)]; H=d1
        elif kind[0]=='2': g.c=[circle(-p/2,d2/2,d2),circle(p/2,d2/2,d2)]; H=d2
        else:
            q=p*L(.86,.86); ys=(0,0,q) if kind[1:]=='u' else (q,q,0); H=q+d2
            g.c=[circle(-p/2,ys[0]+d2/2,d2),circle(p/2,ys[1]+d2/2,d2),circle(0,ys[2]+d2/2,d2)]
        g.H=H
    for kk in('1','2','3u','3d'): dots(kk)
    q=L(.96,.86); g=mark('_3s'); g.c=[xf(c,q,q) for c in out['_3d'].c]; g.H=out['_3d'].H*q
    g=mark('_v'); q=L(74,86); S(g,[(-q,L(130,140)),(0,L(10,16)),(q,L(130,140))],v_=L(48,84),h_=L(44,74),c0='h',c1='h'); g.H=L(130,140)
    g=mark('_hz'); hz(g,L(-82,-84),mh/2,.72,L(46,74),L(42,64)); g.H=.72*L(208,226)+mh
    def fin(n,H,below): g=out[n]; g.H=H; g.below=below
    sl=lambda g,y:S(g,[(-L(94,100),y),(L(94,100),y+L(64,66))],v_=mv,h_=mh,c0='v',c1='v')
    g=mark('fatha'); sl(g,mh/2); fin('fatha',L(64,66)+mh,0)
    g=mark('kasra'); sl(g,mh/2); fin('kasra',L(64,66)+mh,1)
    st=L(88,112)
    g=mark('fathatan'); sl(g,mh/2); sl(g,mh/2+st); fin('fathatan',L(64,66)+mh+st,0)
    g=mark('kasratan'); sl(g,mh/2); sl(g,mh/2+st); fin('kasratan',L(64,66)+mh+st,1)
    def sw(g,x,y=0):
        w=L(84,96); b=y+L(84,86); tt=y+L(196,218)-mh/2; r=L(38,42)
        S(g,[(x-w/2,tt,r),(x+w/2,tt,r),(x+w/2,b,r),(x-w/2,b,r)],True,v_=mv,h_=mh)
        S(g,[(x+w/2,(b+tt)/2),(x+w/2,y+mh/2,L(44,52)),(x-w/2-L(34,30),y+mh/2)],v_=mv,h_=mh)
    g=mark('damma'); sw(g,L(10,10)); fin('damma',L(196,218),0)
    g=mark('dammatan'); sw(g,L(104,124)); sw(g,-L(84,104)); fin('dammatan',L(196,218),0)
    g=mark('shadda'); w=L(82,96); tp=L(136,152); r=L(34,40)
    S(g,[(-w,tp),(-w,mh/2,r),(0,mh/2,r),(0,tp-10)],v_=mv,h_=mh); S(g,[(0,tp-10),(0,mh/2,r),(w,mh/2,r),(w,tp)],v_=mv,h_=mh); fin('shadda',tp,0)
    g=mark('sukun'); w=L(56,66); S(g,[(-w,mh/2,w*.94),(w,mh/2,w*.94),(w,mh/2+2*w,w*.94),(-w,mh/2+2*w,w*.94)],True,v_=mv,h_=mh); fin('sukun',2*w+mh,0)
    g=mark('alefabove'); S(g,[(0,L(200,214)),(0,0)],v_=mv,h_=mh); fin('alefabove',L(200,214),0)
    g=mark('madda'); q=L(140,146); y=mh/2; u=L(58,58)
    S(g,[(-q,y),(-q*.36,y+u,(50,50)),(q*.36,y,(50,50)),(q,y+u)],v_=mv,h_=mh,c0='v',c1='v'); fin('madda',u+mh,0)
    g=mark('hamzaabove'); g.c=list(out['_hz'].c); fin('hamzaabove',out['_hz'].H,0)
    g=mark('hamzabelow'); g.c=list(out['_hz'].c); fin('hamzabelow',out['_hz'].H,1)
    # ---------- persian / arabic digits
    top=A
    def dg_(n,w): g=G(w); reg(n,g); return g
    F=lambda n:'fa.'+n
    g=dg_(F('zero'),L(340,384)); c=L(172,178); w=L(82,96); yc=L(290,290)
    S(g,[(g.adv/2-w,yc-w,w*.94),(g.adv/2+w,yc-w,w*.94),(g.adv/2+w,yc+w,w*.94),(g.adv/2-w,yc+w,w*.94)],True)
    g=dg_(F('one'),L(330,352)); x=g.adv-SB-V
    S(g,[(x-L(110,104),A),(x,L(500,500),(L(110,110),L(130,130))),(x,0)],c0='h')
    def cup(g,x,w,n):
        yb=L(452,440)+0; r=L(76,78)
        S(g,[(x,A),(x,0)])
        for i in range(n): S(g,[(x+w*i,A if i==0 else A-L(24,24)),(x+w*i,yb,r),(x+w*(i+1),yb,r),(x+w*(i+1),A-(L(24,24) if i<n-1 else 0))])
    g=dg_(F('two'),SB+v+L(260,284)+L(68,54)); cup(g,SB+V,L(260,284),1)
    g=dg_(F('three'),SB+v+2*L(196,222)+L(68,54)); cup(g,SB+V,L(196,222),2)
    g=dg_(F('four'),L(500,530)); x=SB+V; y0=L(388,372); y1=A-hb; xc=x+L(130,140); xe=g.adv-L(56,46); rr=(y1-y0)*.46
    S(g,[(x,A),(x,0)]); S(g,[(xe-L(16,10),y1),(xc,y1,rr),(xc,y0,rr),(xe,y0)]); S(g,[(x,y0),(xc+rr,y0)])
    g=dg_(F('five'),L(596,620)); m=g.adv/2; q=g.adv/2-SR-V; y0=hb
    S(g,[(m,A-L(44,70)),(m+q,L(330,330),(L(230,230),L(130,120))),(m+q,y0,L(118,112)),(m,y0,L(110,104)),(m,L(214,210))],c0='v',c1='b')
    S(g,[(m,A-L(44,70)),(m-q,L(330,330),(L(230,230),L(130,120))),(m-q,y0,L(118,112)),(m,y0,L(110,104)),(m,L(214,210))],c0='v',c1='b')
    g=dg_(F('six'),L(500,524)); y1=A-hb; y0=L(388,376); xc=L(92,86)+V; xe=g.adv-L(52,42); rr=(y1-y0)*.46
    S(g,[(xe-L(36,30),y1),(xc,y1,rr),(xc,y0,rr),(xe,y0)]); S(g,[(xe,y0+hb-vt((xe,y0),(L(150,150),L(180,180)))),(L(150,150),L(180,180),(L(190,190),L(90,90))),(L(128,128),0)],c0='v',c1='h')
    def vee(g,up):
        m=g.adv/2; q=g.adv/2-L(34,26)-V*1.02; Y=lambda y:y if up else A-y
        S(g,[(m-q,Y(A)),(m,Y(L(-60,-40))),(m+q,Y(A))],c0='h',c1='h') if 0 else None
        for s in(-1,1): S(g,[(m+s*q,Y(A)),(m+s*V*.12,Y(0))],c0='h',c1='h')
    g=dg_(F('seven'),L(540,576)); vee(g,1); g=dg_(F('eight'),L(540,576)); vee(g,0)
    g=dg_(F('nine'),L(500,520)); x=g.adv-SB-V; w=L(280,300); ring(g,x-w,x,L(330,318),A+L(8,8)-hb); S(g,[(x,L(500,500)),(x,0)])
    g=dg_('ar.four',L(470,494)); xl=L(92,84)+V; xe=g.adv-L(52,42); ym=L(372,366); y1=A-hb
    r=(y1-ym)*.46; S(g,[(xe-L(20,14),y1),(xl+20,y1,r),(xl+20,ym,r),(xe-L(40,36),ym)]); r=(ym-hb)*.46; S(g,[(xe-L(40,36),ym),(xl,ym,r),(xl,hb,r),(xe,hb)])
    g=dg_('ar.five',L(520,548)); q=g.adv/2-SR-V; ring(g,g.adv/2-q,g.adv/2+q,hb+L(20,20),L(580,596)-hb,q*.96)
    g=dg_('ar.six',L(470,494)); x=g.adv-SB-V; S(g,[(L(52,42),A),(L(52,42)+V,A)][:0] or [(L(56,46),A-hb),(x,A-hb,L(80,84)),(x,0)])
    # punctuation natively drawn
    g=dg_('ar.decimal',L(280,316)); S(g,[(L(196,212),L(140,170)),(L(90,100),L(-120,-120))],c0='h',c1='h')
    g=dg_('ar.percent',L(640,690)); S(g,[(L(500,528),A),(L(140,162),0)],c0='h',c1='h',v_=L(58,104)); g.c+=[circle(L(150,150),L(560,560),d1),circle(L(490,540),L(140,140),d1)]
    # ================= composites
    def comp(n,b,parts):
        """parts: list of (mark,'t'|'b'|'i'(in bowl)|(dx,dy))"""
        g=out[b].copy(); 
        for mk,pos in parts:
            m=out[mk]; dy=0;dx=0
            if isinstance(pos,tuple): pos,dx,dy=pos
            if pos=='t': x,y=g.a['top']; y+=GAP; g.a['top']=(x,y+m.H+dy)
            elif pos=='b': x,y=g.a['bottom']; y-=GAP+m.H; g.a['bottom']=(x,y+dy)
            elif pos=='i': x,y=g.a['bottom']; y-=m.H/2; g.a['bottom']=(x,-290)
            g.c+=[xf(c,1,1,x+dx,y+dy) for c in m.c]
        out[n]=g
    F4=('','.init','.medi','.fina'); F2=('','.fina')
    for f in F4:
        for n,m,p in(('behd','_1','b'),('peh','_3d','b'),('teh','_2','t'),('theh','_3u','t')): comp(n+f,'beh'+f,[(m,p)])
        if f in('','.fina'):
            comp('noond'+f,'noon'+f,[('_1',('t',0,L(-10,-6)))]); comp('jeem'+f,'hah'+f,[('_1','i')]); comp('cheh'+f,'hah'+f,[('_3s',('i',L(16,34),L(-8,-34)))])
            comp('yehdot'+f,'yeh'+f,[('_2','b')]); comp('yehhz'+f,'yeh'+f,[('_hz','t')])
            comp('yehv'+f,'yeh'+f,[('_v','t')])
        else:
            comp('noond'+f,'beh'+f,[('_1','t')]); comp('jeem'+f,'hah'+f,[('_1','b')]); comp('cheh'+f,'hah'+f,[('_3d','b')])
            comp('yehdot'+f,'beh'+f,[('_2','b')]); comp('yehhz'+f,'beh'+f,[('_hz','t')]); out['yeh'+f]=None
            comp('yehv'+f,'beh'+f,[('_v','t')])
        comp('khah'+f,'hah'+f,[('_1','t')]); comp('sheen'+f,'seen'+f,[('_3u','t')]); comp('dad'+f,'sad'+f,[('_1','t')])
        comp('zah'+f,'tah'+f,[('_1','t')]); comp('ghain'+f,'ain'+f,[('_1','t')]); comp('fehd'+f,'feh'+f,[('_1','t')]); comp('veh'+f,'feh'+f,[('_3u','t')])
        comp('qafd'+f,('qaf' if f in('','.fina') else 'feh')+f,[('_2','t')])
        comp('lamv'+f,'lam'+f,[('_v','t')] if f in('.init','.medi') else [('_v',('t',L(10,10),0))])
    for f in('.init','.medi'): out['yeh'+f]=out['yehdot'+f]; out['kafar'+f]=out['kaf'+f]
    for f in F2:
        comp('thal'+f,'dal'+f,[('_1','t')]); comp('zain'+f,'reh'+f,[('_1','t')]); comp('jeh'+f,'reh'+f,[('_3u','t')]); comp('rehv'+f,'reh'+f,[('_v','b')])
        comp('wawhz'+f,'waw'+f,[('_hz','t')]); comp('wawv'+f,'waw'+f,[('_v','t')]); comp('tehm'+f,'heh'+f,[('_2','t')]); comp('hehhz'+f,'heh'+f,[('_hz','t')])
        for b in('alef','lamalef'):
            comp(b+'madda'+f,b+f,[('madda',('t',0,-GAP*.3))]); comp(b+'hz'+f,b+f,[('_hz',('t',0,-GAP*.3))]); comp(b+'hzb'+f,b+f,[('_hz','b')])
    # rial
    g=G(0); 
    x=0
    for n in('lam','alef.fina','yehdot.init','reh'):
        o=out[n]; g.c+=[xf(c,1,1,x,0) for c in o.c]; x+=o.adv
    g.adv=x; an(g,x/2,A); out['rial']=g
    return out

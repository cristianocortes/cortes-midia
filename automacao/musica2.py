"""Trilhas originais (sem direitos autorais) em ritmos virais, com suspense no inicio e DROP no gancho.
Uso: python3 musica2.py saida.wav duracao_seg estilo [seed]
estilos: phonk, funk_br, trap_suspense, afrohouse, reggaeton, drill, epic, future_bass, tech_house
Estrutura: intro de suspense (filtro + riser + tique-taque) ate DROP em ~2,4 s; break curto no meio e novo drop; final abaixa nos ultimos 4-5 s.
"""
import numpy as np, sys, wave
from scipy.signal import lfilter, fftconvolve, butter
SR=44100
STYLES=['phonk','funk_br','trap_suspense','afrohouse','reggaeton','drill','epic','future_bass','tech_house']
def mtof(n): return 440*2**((n-69)/12)
def t_(L): return np.arange(L)/SR
def lp(x,fc,o=2):
    b,a=butter(o,min(fc/(SR/2),0.99),'low'); return lfilter(b,a,x)
def hp(x,fc,o=2):
    b,a=butter(o,min(fc/(SR/2),0.99),'high'); return lfilter(b,a,x)
def bp(x,lo,hi):
    b,a=butter(2,[lo/(SR/2),min(hi/(SR/2),0.99)],'band'); return lfilter(b,a,x)
def adsr(L,a=0.005,d=0.1,s=0.7,r=0.05):
    e=np.full(L,s,float); ai=min(int(a*SR),L); di=min(int(d*SR),L-ai); ri=min(int(r*SR),L)
    if ai: e[:ai]=np.linspace(0,1,ai)
    if di: e[ai:ai+di]=np.linspace(1,s,di)
    if ri: e[-ri:]*=np.linspace(1,0,ri)
    return e
def saw(f,L,det=0.0,n=3):
    t=t_(L); out=np.zeros(L)
    ds=[0] if n==1 else np.linspace(-det,det,n)
    for d in ds: out+=2*((t*f*(1+d)+np.random.rand())%1)-1
    return out/len(ds)
def sq(f,L): return np.sign(np.sin(2*np.pi*f*t_(L)))
def sine(f,L): return np.sin(2*np.pi*f*t_(L))
# ---------- bateria ----------
def kick808(L,f0=48,dist=1.5,dec=2.2):
    t=t_(L); f=f0+90*np.exp(-t*35); ph=2*np.pi*np.cumsum(f)/SR
    x=np.sin(ph)*np.exp(-t*dec); return np.tanh(x*dist)/np.tanh(dist)
def kick(L):
    t=t_(L); f=48+140*np.exp(-t*40); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def clap(L,rng):
    t=t_(L); n=rng.uniform(-1,1,L); n=bp(n,900,6000)
    e=np.exp(-t*25)+0.6*np.exp(-np.maximum(t-0.012,0)*30)*(t>0.012)+0.5*np.exp(-np.maximum(t-0.024,0)*18)*(t>0.024)
    return n*e*0.6
def snare(L,rng):
    t=t_(L); n=hp(rng.uniform(-1,1,L),1500); return (n*0.7+sine(185,L)*0.5)*np.exp(-t*16)*0.55
def hat(L,rng,dec=55,o=False):
    t=t_(L); n=hp(rng.uniform(-1,1,L),7000); return n*np.exp(-t*(12 if o else dec))*0.32
def cowbell(f,L):
    t=t_(L); x=(sq(f,L)+sq(f*1.48,L))*0.5; x=bp(x,500,3500); return x*np.exp(-t*9)*0.45
def tom(f,L):
    t=t_(L); fr=f*(1+0.5*np.exp(-t*30)); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*10)
def shaker(L,rng):
    t=t_(L); return hp(rng.uniform(-1,1,L),5000)*np.exp(-t*40)*0.18
def taiko(L,rng):
    t=t_(L); return (np.sin(2*np.pi*np.cumsum(60+60*np.exp(-t*20))/SR)*np.exp(-t*5)+lp(rng.uniform(-1,1,L),600)*np.exp(-t*12)*0.6)
# ---------- melodicos ----------
def pluck(f,L,bright=4000):
    t=t_(L); x=saw(f,L,0.004,3)*0.6+sine(f*2,L)*0.2; return lp(x,bright)*np.exp(-t*7)
def piano(f,L):
    t=t_(L); x=sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(1.5+k*1.2))/k**1.3 for k in range(1,7))
    return x*adsr(L,0.002,0.05,1,0.08)*0.5
def supersaw(f,L,fc=5000): return lp(saw(f,L,0.012,7),fc)
def pad(ch,L,fc=1800): return lp(sum(saw(mtof(n),L,0.006,3) for n in ch)/len(ch),fc)*adsr(L,0.35,0.3,0.85,0.4)
def bass808(f,L,glide_to=None,dist=2.0):
    t=t_(L); fr=np.full(L,f) if glide_to is None else f+(glide_to-f)*np.clip(t/0.12,0,1)
    x=np.sin(2*np.pi*np.cumsum(fr)/SR); x=np.tanh(x*dist)/np.tanh(dist); return x*adsr(L,0.004,0.2,0.85,0.06)
def riser(L,rng):
    t=t_(L); n=rng.uniform(-1,1,L); out=np.zeros(L); seg=2048
    for i in range(0,L,seg):
        fc=300+12000*(i/L)**2; out[i:i+seg]=lp(n[i:i+seg],fc)
    return out*(t/t[-1])**2*0.35
def impact(L,rng):
    t=t_(L); return (np.sin(2*np.pi*np.cumsum(40+80*np.exp(-t*8))/SR)*np.exp(-t*2.5)+lp(rng.uniform(-1,1,L),2500)*np.exp(-t*6)*0.5)
def reverb(x,sec=1.6,mix=0.22,rng=None):
    rng=rng or np.random.default_rng(0); L=int(sec*SR); ir=rng.uniform(-1,1,L)*np.exp(-t_(L)*4.5/sec); ir=lp(ir,6000)
    w=fftconvolve(x,ir)[:len(x)]; w/=np.max(np.abs(w))+1e-9; return x+w*mix*np.max(np.abs(x))
# ---------- estilos ----------
CFG={
 'phonk':      dict(bpm=130,key=50,prog=[[0,3,7],[-4,0,3],[-2,2,5],[-5,-2,2]]),
 'funk_br':    dict(bpm=130,key=52,prog=[[0,3,7],[0,3,7],[-4,0,3],[-2,2,5]]),
 'trap_suspense':dict(bpm=140,key=49,prog=[[0,3,7],[1,5,8],[-4,0,3],[-5,-1,2]]),
 'afrohouse':  dict(bpm=122,key=53,prog=[[0,3,7,10],[-4,0,3,7],[-2,2,5,9],[-5,-2,2,5]]),
 'reggaeton':  dict(bpm=95,key=55,prog=[[0,3,7],[-4,0,3],[-7,-4,0],[-2,2,5]]),
 'drill':      dict(bpm=142,key=48,prog=[[0,3,7],[0,3,8],[-2,1,5],[-4,-1,3]]),
 'epic':       dict(bpm=100,key=45,prog=[[0,3,7],[-4,0,3],[-7,-4,0],[-2,2,5]]),
 'future_bass':dict(bpm=150,key=54,prog=[[0,4,7,11],[-3,0,4,7],[-7,-3,0,4],[-5,-1,2,5]]),
 'tech_house': dict(bpm=126,key=51,prog=[[0,3,7],[0,3,7],[-2,2,5],[-4,0,3]]),
}
def gerar(dur,estilo='phonk',seed=1):
    rng=np.random.default_rng(seed); np.random.seed(seed)
    c=CFG[estilo]; bpm=c['bpm']*(1+rng.uniform(-0.03,0.03)); beat=60/bpm; s16=beat/4; bar=beat*4
    key=c['key']+int(rng.integers(-2,3)); prog=[[key+i for i in ch] for ch in c['prog']]
    N=int((dur+1)*SR); D=np.zeros(N); B=np.zeros(N); M=np.zeros(N); P=np.zeros(N); FX=np.zeros(N)
    drop=2.4; brk=dur*0.58; brk_len=bar if dur>20 else 0
    def put(buf,x,t,g=1.0):
        s=int(t*SR);
        if s>=N or s<0: return
        e=min(N,s+len(x)); buf[s:e]+=x[:e-s]*g
    def on(t): return t>=drop and not (brk<=t<brk+brk_len)
    # melodia (motivo fixo por seed, 2 compassos)
    mot=[(int(rng.integers(0,16)),int(rng.integers(0,3))) for _ in range(int(rng.integers(5,9)))]
    t=0.0; b=0
    while t<dur+bar:
        ch=prog[b%len(prog)]; root=ch[0]
        # pad / acordes
        if estilo in('trap_suspense','epic','drill'): put(P,pad([n+12 for n in ch],int(bar*SR),1200),t,0.22)
        elif estilo=='future_bass':
            for k in range(8):
                tt=t+k*s16*2
                if on(tt): put(P,sum(supersaw(mtof(n+12),int(s16*2*SR*0.9),6000) for n in ch)/len(ch)*adsr(int(s16*2*SR*0.9),0.005,0.05,0.8,0.04),tt,0.30)
            if t<drop: put(P,pad([n+12 for n in ch],int(bar*SR),900),t,0.25)
        else: put(P,pad([n+12 for n in ch],int(bar*SR),1500 if t>=drop else 600),t,0.14 if t>=drop else 0.22)
        # piano suspense na intro / break (todos)
        if t<drop or (brk<=t<brk+brk_len):
            for k,n in enumerate([ch[0]+24,ch[1]+24,ch[2]+24,ch[1]+24]):
                put(M,piano(mtof(n),int(beat*1.6*SR)),t+k*beat,0.25)
        # melodia principal
        for pos,deg in mot:
            tt=t+(pos+(16 if b%2 else 0)*0)*s16
            if not on(tt): continue
            n=ch[deg]+24
            if estilo=='phonk': put(M,cowbell(mtof(n+12),int(s16*2*SR)),tt,0.55)
            elif estilo in('trap_suspense','drill'): put(M,piano(mtof(n+12),int(beat*1.2*SR)),tt,0.30)
            elif estilo=='epic': put(M,lp(saw(mtof(n+12),int(s16*2*SR),0.01,5),3000)*adsr(int(s16*2*SR),0.01,0.1,0.7,0.05),tt,0.22)
            elif estilo=='future_bass': put(M,sine(mtof(n+24),int(s16*SR))*np.exp(-t_(int(s16*SR))*10),tt,0.22)
            else: put(M,pluck(mtof(n+12),int(beat*SR)),tt,0.28)
        # bateria + baixo
        for k in range(16):
            tt=t+k*s16
            if tt>=dur: break
            ativo=on(tt)
            if estilo=='phonk':
                if ativo and k in(0,6,10): put(D,kick808(int(0.5*SR),44+root%12,3.0,3),tt,0.9)
                if ativo and k in(4,12): put(D,clap(int(0.3*SR),rng),tt,0.8)
                if ativo and k%2==0: put(D,hat(int(0.06*SR),rng),tt,0.6)
                if ativo and k in(0,6,10): put(B,bass808(mtof(root-12),int(s16*3*SR),dist=3),tt,0.55)
            elif estilo=='funk_br':
                if ativo and k in(0,3,6,8,11,14): put(D,kick(int(0.25*SR)),tt,0.9)
                if ativo and k in(4,12): put(D,clap(int(0.3*SR),rng),tt,0.85)
                if ativo and k in(2,7,10,13,15): put(D,tom(220 if k%2 else 160,int(0.15*SR)),tt,0.35)
                if ativo and k%2==1: put(D,hat(int(0.04*SR),rng),tt,0.4)
                if ativo and k in(0,3,6,8,11,14): put(B,bass808(mtof(root-12),int(s16*2*SR),dist=2.5),tt,0.5)
            elif estilo in('trap_suspense','drill'):
                kpat=(0,10) if estilo=='trap_suspense' else (0,7,11)
                if ativo and k in kpat: put(D,kick(int(0.3*SR)),tt,0.7)
                if ativo and k==8: put(D,snare(int(0.3*SR),rng) if estilo=='drill' else clap(int(0.3*SR),rng),tt,0.8)
                if ativo:
                    roll=(b%2==1 and k>=12)
                    for r in range(3 if roll else 1): put(D,hat(int(0.04*SR),rng),tt+r*s16/3,0.5)
                if ativo and k in kpat: put(B,bass808(mtof(root-12),int(s16*(6 if k==0 else 4)*SR),glide_to=mtof(root-12+(7 if estilo=='drill' and k==7 else 0)),dist=2.2),tt,0.6)
            elif estilo=='afrohouse':
                if ativo and k%4==0: put(D,kick(int(0.35*SR)),tt,0.85)
                if ativo and k in(3,7,10,14): put(D,tom(140+30*(k%3),int(0.2*SR)),tt,0.45)
                if ativo: put(D,shaker(int(0.05*SR),rng),tt,0.8 if k%2 else 0.4)
                if ativo and k in(4,12): put(D,clap(int(0.25*SR),rng),tt,0.5)
                if ativo and k in(0,3,6,10): put(B,lp(saw(mtof(root-12),int(s16*2*SR),0,1),400)*adsr(int(s16*2*SR)),tt,0.5)
            elif estilo=='reggaeton':
                if ativo and k in(0,8): put(D,kick(int(0.3*SR)),tt,0.85)
                if ativo and k in(3,6,11,14): put(D,snare(int(0.2*SR),rng),tt,0.65)
                if ativo and k%2==0: put(D,hat(int(0.05*SR),rng),tt,0.35)
                if ativo and k in(0,3,8,11): put(B,bass808(mtof(root-12),int(s16*3*SR),dist=1.6),tt,0.5)
            elif estilo=='epic':
                if ativo and k in(0,3,6,8,10,12,14): put(D,taiko(int(0.6*SR),rng),tt,0.55 if k else 0.8)
                if ativo and k in(4,12): put(D,snare(int(0.3*SR),rng),tt,0.4)
                if ativo and k%2==0: put(B,lp(saw(mtof(root-12),int(s16*1.8*SR),0.004,3),700)*adsr(int(s16*1.8*SR)),tt,0.4)
            elif estilo=='future_bass':
                if ativo and k in(0,10): put(D,kick(int(0.3*SR)),tt,0.85)
                if ativo and k==8: put(D,clap(int(0.3*SR),rng)+snare(int(0.3*SR),rng),tt,0.6)
                if ativo and k%2==0: put(D,hat(int(0.04*SR),rng),tt,0.35)
                if ativo and k in(0,10): put(B,bass808(mtof(root-12),int(s16*4*SR),dist=1.4),tt,0.45)
            elif estilo=='tech_house':
                if ativo and k%4==0: put(D,kick(int(0.3*SR)),tt,0.9)
                if ativo and k in(4,12): put(D,clap(int(0.25*SR),rng),tt,0.6)
                if ativo and k%4==2: put(D,hat(int(0.12*SR),rng,o=True),tt,0.5)
                if ativo: put(D,hat(int(0.03*SR),rng),tt,0.2)
                if ativo and k in(2,3,6,10,11,14): put(B,lp(saw(mtof(root-12+(12 if k in(3,11) else 0)),int(s16*0.9*SR),0,1),900)*adsr(int(s16*0.9*SR)),tt,0.45)
            # tique-taque de suspense na intro
            if not ativo and t<drop and k%4==0: put(FX,hp(np.random.uniform(-1,1,int(0.02*SR)),3000)*np.exp(-t_(int(0.02*SR))*200),tt,0.5)
        t+=bar; b+=1
    # riser + impacto nos drops
    for dt in [drop]+([brk+brk_len] if brk_len else []):
        L=int(min(2.0,dt)*SR); put(FX,riser(L,rng),dt-L/SR,1.0); put(FX,impact(int(2*SR),rng),dt,0.8)
    # sidechain nos pads/baixo (estilos de pista)
    tt=t_(N)
    if estilo in('afrohouse','tech_house','future_bass','phonk','funk_br'):
        ph=(tt%beat)/beat; sc=0.35+0.65*np.clip(ph*3.5,0,1); P*=sc; M*=0.6+0.4*sc
    # intro filtrada
    lpmask=tt<drop
    mix=hp(D,30)+B+reverb(M,1.4,0.28,rng)+reverb(P,2.2,0.3,rng)+reverb(FX,1.8,0.25,rng)
    intro=lp(mix,900); mix[lpmask]=intro[lpmask]*3.2
    mix=mix[:int(dur*SR)]
    mix=np.tanh(mix/ (np.percentile(np.abs(mix),99.5)+1e-9)*1.2)  # cola/loudness
    fi=int(0.05*SR); mix[:fi]*=np.linspace(0,1,fi)
    fo=int(min(4.5,dur/3)*SR); mix[-fo:]*=np.linspace(1,0,fo)**1.4
    mix=mix/ (np.max(np.abs(mix))+1e-9)*0.9
    st=np.stack([mix,np.roll(mix,int(0.011*SR))*0.95+mix*0.05],1)
    return (st*32767).astype(np.int16)
def salvar(path,data):
    w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes()); w.close()
if __name__=='__main__':
    out=sys.argv[1]; dur=float(sys.argv[2]); est=sys.argv[3]; seed=int(sys.argv[4]) if len(sys.argv)>4 else 1
    salvar(out,gerar(dur,est,seed)); print('ok',out)

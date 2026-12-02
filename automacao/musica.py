"""Gera trilha original (sem direitos autorais) para os videos.
Uso: python3 musica.py saida.wav duracao_seg [estilo] [seed]
estilos: tropical, lofi, house, cinematic
"""
import numpy as np, sys, wave
SR=44100
def note(n): return 440*2**((n-69)/12)
def env(n,a=0.005,d=0.1,s=0.6,r=0.1,length=None):
    L=length or n; e=np.ones(L)*s
    ai=min(int(a*SR),L); di=int(d*SR); ri=min(int(r*SR),L)
    e[:ai]=np.linspace(0,1,ai) if ai else 1
    e[ai:ai+di]=np.linspace(1,s,len(e[ai:ai+di]))
    if ri: e[-ri:]*=np.linspace(1,0,ri)
    return e
def saw(f,L,det=0):
    t=np.arange(L)/SR; out=np.zeros(L)
    for d in ([0] if not det else [-det,0,det]):
        ff=f*(1+d); out+=2*((t*ff)%1)-1
    return out/ (3 if det else 1)
def sine(f,L): return np.sin(2*np.pi*f*np.arange(L)/SR)
def lowpass(x,a):
    y=np.zeros_like(x); acc=0
    # simple one-pole via cumulative filter (vectorized with lfilter if scipy)
    try:
        from scipy.signal import lfilter; return lfilter([a],[1,-(1-a)],x)
    except Exception:
        for i,v in enumerate(x): acc+=a*(v-acc); y[i]=acc
        return y
def kick(L):
    t=np.arange(L)/SR; f=50+120*np.exp(-t*30)
    ph=2*np.pi*np.cumsum(f)/SR; return np.sin(ph)*np.exp(-t*7)
def hat(L,rng):
    t=np.arange(L)/SR; n=rng.uniform(-1,1,L); n=n-lowpass(n,0.3); return n*np.exp(-t*60)*0.35
def snare(L,rng):
    t=np.arange(L)/SR; n=rng.uniform(-1,1,L); return (n*0.6+np.sin(2*np.pi*190*t)*0.4)*np.exp(-t*18)*0.5
PROG={'tropical':[[57,60,64,67],[53,57,60,64],[48,52,55,60],[55,59,62,67]],  # Am F C G
      'lofi':[[50,53,57,60],[55,59,62,65],[48,52,55,59],[57,60,64,67]],
      'house':[[57,60,64],[53,57,60],[55,59,62],[52,55,59]],
      'cinematic':[[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,55]]}
BPM={'tropical':112,'lofi':82,'house':124,'cinematic':90}
def gerar(dur,estilo='tropical',seed=1):
    rng=np.random.default_rng(seed)
    bpm=BPM[estilo]; beat=60/bpm; bar=beat*4
    N=int(dur*SR)+SR; mix=np.zeros(N)
    prog=PROG[estilo]; nb=int(dur/bar)+2
    for b in range(nb):
        t0=int(b*bar*SR); chord=prog[b%len(prog)]; L=int(bar*SR)
        if t0>=N: break
        L=min(L,N-t0)
        # pad
        pad=sum(saw(note(n),L,0.004) for n in chord)/len(chord)
        pad=lowpass(pad,0.04 if estilo!='house' else 0.07)*env(L,0.3,0.4,0.8,0.3)*0.22
        mix[t0:t0+L]+=pad
        # bass
        root=chord[0]-12
        for k in range(4 if estilo!='lofi' else 2):
            s=t0+int(k*beat*(1 if estilo!='lofi' else 2)*SR)+ (int(beat/2*SR) if estilo in('tropical','house') else 0)
            l=int(beat*0.45*SR)
            if s+l<N: mix[s:s+l]+=lowpass(saw(note(root),l),0.08)*env(l,0.005,0.1,0.7,0.05)*0.35
        # pluck melody (tropical/house)
        if estilo in('tropical','house','lofi'):
            pattern=rng.choice([0,1],size=8,p=[0.35,0.65])
            for k in range(8):
                if not pattern[k]: continue
                s=t0+int(k*beat/2*SR); l=int(beat/2*SR)
                if s+l>=N: continue
                n=rng.choice(chord)+12+(12 if estilo=='tropical' and rng.random()<0.3 else 0)
                tone=sine(note(n),l)*0.6+sine(note(n)*2,l)*0.25
                mix[s:s+l]+=tone*np.exp(-np.arange(l)/SR*(9 if estilo!='lofi' else 5))*0.16
        # drums (enter after intro bar)
        if b>=1 or estilo=='house':
            for k in range(4):
                s=t0+int(k*beat*SR); l=int(beat*SR)
                if s+l>=N: continue
                if estilo!='cinematic' and not (estilo=='lofi' and k%2): mix[s:s+l]+=kick(l)*0.55
                if estilo=='lofi' and k in(1,3): mix[s:s+l]+=snare(l,rng)*0.6
                if estilo=='tropical' and k in(1,3): mix[s:s+l]+=snare(l,rng)*0.35
                h=s+int(beat/2*SR)
                if estilo!='cinematic' and h+l<N: mix[h:h+l]+=hat(l,rng)*(0.6 if estilo!='lofi' else 0.35)
            if estilo=='cinematic' and b%2==1:
                s=t0; l=int(bar*SR)
                if s+l<N: mix[s:s+l]+=kick(l)*0.7
    mix=mix[:int(dur*SR)]
    # sidechain-ish pump for house/tropical
    if estilo in('house','tropical'):
        t=np.arange(len(mix))/SR; ph=(t%beat)/beat; mix*=0.75+0.25*np.clip(ph*4,0,1)
    # fade in 0.3s, fade out last 5s
    fi=int(0.3*SR); mix[:fi]*=np.linspace(0,1,fi)
    fo=int(min(5,dur/3)*SR); mix[-fo:]*=np.linspace(1,0,fo)**1.5
    mix/=np.max(np.abs(mix))+1e-9; mix*=0.89
    st=np.stack([mix,np.roll(mix,int(0.012*SR))*0.96],1)
    return (st*32767).astype(np.int16)
def salvar(path,data):
    w=wave.open(path,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes()); w.close()
if __name__=='__main__':
    out=sys.argv[1]; dur=float(sys.argv[2]); est=sys.argv[3] if len(sys.argv)>3 else 'tropical'; seed=int(sys.argv[4]) if len(sys.argv)>4 else 1
    salvar(out,gerar(dur,est,seed)); print('ok',out)

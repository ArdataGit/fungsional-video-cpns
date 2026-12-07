import numpy as np, wave, ast
ev, total = ast.literal_eval(open('events.txt').read())
SR=44100; N=int(total*SR)+SR; out=np.zeros(N)
t=lambda d: np.arange(int(d*SR))/SR
def add(sig,at,g=1.0):
    i=int(at*SR)
    if i<0: sig=sig[-i:]; i=0
    j=min(N,i+len(sig)); out[i:j]+=sig[:j-i]*g
def env(d,a=0.005,r=None):
    x=t(d); e=np.minimum(1,x/a); 
    return e*np.exp(-x/(r or d/4))
rng=np.random.default_rng(1)
# music: 100 bpm lo-fi
bpm=100; beat=60/bpm
chords=[[261.6,329.6,392.0],[220.0,261.6,329.6],[174.6,220.0,261.6],[196.0,246.9,293.7]]
bass=[65.4,55.0,43.65,49.0]
b=0; tt=0
while tt<total:
    bar=int(b//4)%4; pos=b%4
    if pos in (0,2.5): 
        x=t(0.35); add(np.sin(2*np.pi*(50+90*np.exp(-x*25))*x)*np.exp(-x*9),tt,0.55)
    if pos in (1,3):
        add(rng.standard_normal(int(0.18*SR))*env(0.18,0.002,0.04),tt,0.18)
    for h in (0,0.5):
        add(np.diff(rng.standard_normal(int(0.05*SR)+1))*env(0.05,0.001,0.01),tt+h*beat,0.06)
    if pos==0:
        d=4*beat; x=t(d); e=np.minimum(1,x/0.3)*np.minimum(1,(d-x)/0.4)
        pad=sum(np.sin(2*np.pi*f*x)+0.3*np.sin(2*np.pi*2*f*x) for f in chords[bar])
        add(pad*e,tt,0.035)
        add(np.sin(2*np.pi*bass[bar]*x)*e,tt,0.18)
    # pluck melody arp
    f=chords[bar][int(b*2)%3]*2; x=t(0.3)
    add(np.sin(2*np.pi*f*x)*np.exp(-x*12),tt,0.05)
    b+=0.5; tt+=beat/2
# sfx
for at,k in ev:
    if k=='pop':
        x=t(0.12); add(np.sin(2*np.pi*(400+900*x/0.12)*x)*np.exp(-x*35),at,0.35)
    elif k=='tick':
        x=t(0.06); add(np.sin(2*np.pi*1800*x)*np.exp(-x*80),at,0.25)
    elif k=='ding':
        x=t(0.8); add((np.sin(2*np.pi*1318.5*x)+0.5*np.sin(2*np.pi*1975.5*x))*np.exp(-x*5),at,0.22)
    elif k=='whoosh':
        n=rng.standard_normal(int(0.5*SR)); n=np.convolve(n,np.ones(30)/30,'same'); x=t(0.5)
        add(n*np.sin(np.pi*x/0.5)**2,at-0.1,0.5)
    elif k=='buzz':
        x=t(0.35); add(np.sign(np.sin(2*np.pi*110*x))*np.exp(-x*6)*(1+np.sin(2*np.pi*8*x))/2,at,0.12)
    elif k=='tada':
        for i,f in enumerate([523.3,659.3,784.0,1046.5]):
            x=t(0.9); add((np.sin(2*np.pi*f*x)+0.3*np.sin(4*np.pi*f*x))*np.exp(-x*3.5),at+i*0.08,0.15)
out=out[:int(total*SR)]
fo=int(1.2*SR); out[-fo:]*=np.linspace(1,0,fo)
out=out/np.max(np.abs(out))*0.85
w=wave.open('music.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()

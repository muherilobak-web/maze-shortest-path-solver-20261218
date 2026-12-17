import os

T01 = bytes(49 if i in (46,83,69) else 48 for i in range(256))
TNORM = bytes(46 if i in (83,69) else i for i in range(256))
_masks={}
def expand_masks(M):
    r=_masks.get(M)
    if r is None:
        def pat(p): return int.from_bytes((p*((M//len(p))+1))[:M],'little')
        r=(pat(b'\x0f\x00\x00\x00\x0f\x00\x00\x00'),
           pat(b'\x03\x00\x03\x00\x03\x00\x03\x00'),
           pat(b'\x01'*8))
        _masks[M]=r
    return r

def bidir_cont(g,W,fa,fb,da,db):
    while fa and fb:
        if len(fa)<len(fb) or (len(fa)==len(fb) and da<=db):
            na=[]; ap=na.append
            for p in fa:
                q=p+1; v=g[q]
                if v>45:
                    if v==47: return da+db+1
                    g[q]=45; ap(q)
                q=p-1; v=g[q]
                if v>45:
                    if v==47: return da+db+1
                    g[q]=45; ap(q)
                q=p+W; v=g[q]
                if v>45:
                    if v==47: return da+db+1
                    g[q]=45; ap(q)
                q=p-W; v=g[q]
                if v>45:
                    if v==47: return da+db+1
                    g[q]=45; ap(q)
            fa=na; da+=1
        else:
            nb=[]; ap=nb.append
            for p in fb:
                q=p+1; v=g[q]
                if v>44:
                    if v==46: g[q]=47; ap(q)
                    elif v==45: return da+db+1
                q=p-1; v=g[q]
                if v>44:
                    if v==46: g[q]=47; ap(q)
                    elif v==45: return da+db+1
                q=p+W; v=g[q]
                if v>44:
                    if v==46: g[q]=47; ap(q)
                    elif v==45: return da+db+1
                q=p-W; v=g[q]
                if v>44:
                    if v==46: g[q]=47; ap(q)
                    elif v==45: return da+db+1
            fb=nb; db+=1
    return -1

def uni_a_cont(g,W,f,d,db):
    # A marks45, B marks47 (target ball), '.'46
    while f:
        if len(f)==1:
            p=f[0]
            while True:
                cnt=0; nxt=0
                q=p+1; v=g[q]
                if v>45:
                    if v==47: return d+db+1
                    cnt=1; nxt=q
                q=p-1; v=g[q]
                if v>45:
                    if v==47: return d+db+1
                    cnt+=1; nxt=q
                q=p+W; v=g[q]
                if v>45:
                    if v==47: return d+db+1
                    cnt+=1; nxt=q
                q=p-W; v=g[q]
                if v>45:
                    if v==47: return d+db+1
                    cnt+=1; nxt=q
                if cnt==1:
                    g[nxt]=45; p=nxt; d+=1; continue
                if cnt==0: return -1
                f=[p]; break
        nf=[]; ap=nf.append; d+=1
        for p in f:
            q=p+1; v=g[q]
            if v>45:
                if v==47: return d+db
                g[q]=45; ap(q)
            q=p-1; v=g[q]
            if v>45:
                if v==47: return d+db
                g[q]=45; ap(q)
            q=p+W; v=g[q]
            if v>45:
                if v==47: return d+db
                g[q]=45; ap(q)
            q=p-W; v=g[q]
            if v>45:
                if v==47: return d+db
                g[q]=45; ap(q)
        f=nf
    return -1

def uni_b_cont(g,W,f,d,da):
    # B marks47, A marks45, '.'46 ; d=db
    while f:
        if len(f)==1:
            p=f[0]
            while True:
                cnt=0; nxt=0
                q=p+1; v=g[q]
                if v==46: cnt=1; nxt=q
                elif v==45: return da+d+1
                q=p-1; v=g[q]
                if v==46: cnt+=1; nxt=q
                elif v==45: return da+d+1
                q=p+W; v=g[q]
                if v==46: cnt+=1; nxt=q
                elif v==45: return da+d+1
                q=p-W; v=g[q]
                if v==46: cnt+=1; nxt=q
                elif v==45: return da+d+1
                if cnt==1:
                    g[nxt]=47; p=nxt; d+=1; continue
                if cnt==0: return -1
                f=[p]; break
        nf=[]; ap=nf.append; d+=1
        for p in f:
            q=p+1; v=g[q]
            if v>44:
                if v==46: g[q]=47; ap(q)
                elif v==45: return da+d
            q=p-1; v=g[q]
            if v>44:
                if v==46: g[q]=47; ap(q)
                elif v==45: return da+d
            q=p+W; v=g[q]
            if v>44:
                if v==46: g[q]=47; ap(q)
                elif v==45: return da+d
            q=p-W; v=g[q]
            if v>44:
                if v==46: g[q]=47; ap(q)
                elif v==45: return da+d
        f=nf
    return -1

def bitset_solve(m,W,s,e):
    M=len(m)
    O=int(m.translate(T01),2)
    tb=1<<(M-1-e); F=1<<(M-1-s); U=O^F; d=0; nxt_check=64
    while F:
        F=((F<<1)|(F>>1)|(F<<W)|(F>>W))&U; d+=1
        if F&tb: return d
        U^=F
        if d==nxt_check or d==1600:
            nxt_check*=2
            if d>=1600 or (d<=512 and F.bit_count()*3<d):
                return switch_to_percell(m,W,s,e,O,U,F,d)
    return -1

def switch_to_percell(m,W,s,e,O,U,F,d):
    M=len(m); V=O^U
    pb=V.to_bytes((M+7)//8,'little')
    ba=bytearray(M); ba[::8]=pb
    Y=int.from_bytes(ba,'little')
    mc,mb,ma=expand_masks(M)
    Y=(Y|(Y<<28))&mc; Y=(Y|(Y<<14))&mb; Y=(Y|(Y<<7))&ma
    exp=Y.to_bytes(M,'little')[::-1]
    gb=(int.from_bytes(m.translate(TNORM),'little') ^ (int.from_bytes(exp,'little')*3)).to_bytes(M,'little')
    g=list(b'#'*W+gb+b'#'*W); g[e+W]=47
    # frontier cells
    fpb=F.to_bytes((M+7)//8,'little')
    fpb+=b'\x00'*((-len(fpb))%8)
    fa=[]; ap=fa.append
    for wi,w in enumerate(memoryview(fpb).cast('Q')):
        base=wi*64
        while w:
            lsb=w&-w; ap(M-(base+lsb.bit_length()-1)-1+W); w^=lsb
    if len(fa)<=32:
        return uni_a_cont(g,W,fa,d,0)
    return bidir_cont(g,W,fa,[e+W],d,0)

def solve_maze(m,W,R,C,s,e):
    sr,sc=divmod(s,W); er,ec=divmod(e,W)
    man=abs(sr-er)+abs(sc-ec)
    if man==1: return 1
    if R==1 or C==1:
        lo,hi=(s,e) if s<e else (e,s)
        return man if b'#' not in m[lo:hi] else -1
    N=R*C; M=len(m)
    if M<=4096:
        walls=m.count(b'#')
        if walls==0:
            return man
        dens=walls/N
    else:
        step=(M//2048)|1
        sample=m[::step]
        dens=sample.count(b'#')/len(sample)
        if dens==0.0 and m.count(b'#')==0:
            return man
    if N<4000:
        g=list(b'#'*W+m+b'#'*W); g[s+W]=45; g[e+W]=47
        return bidir_cont(g,W,[s+W],[e+W],0,0)
    # probe bidir on bytearray
    g=bytearray(b'#'*W+m+b'#'*W); g[s+W]=45; g[e+W]=47
    fa=[s+W]; fb=[e+W]; da=db=0; expanded=0; exp_a=exp_b=0
    budget=min(2600,max(300,N//40))
    while fa and fb and expanded<=budget:
        if exp_a<=exp_b:
            expanded+=len(fa); exp_a+=len(fa); na=[]; ap=na.append
            for p in fa:
                q=p+1; v=g[q]
                if v>45:
                    if v==47: return da+db+1
                    g[q]=45; ap(q)
                q=p-1; v=g[q]
                if v>45:
                    if v==47: return da+db+1
                    g[q]=45; ap(q)
                q=p+W; v=g[q]
                if v>45:
                    if v==47: return da+db+1
                    g[q]=45; ap(q)
                q=p-W; v=g[q]
                if v>45:
                    if v==47: return da+db+1
                    g[q]=45; ap(q)
            fa=na; da+=1
        else:
            expanded+=len(fb); exp_b+=len(fb); nb=[]; ap=nb.append
            for p in fb:
                q=p+1; v=g[q]
                if v>44:
                    if v==46: g[q]=47; ap(q)
                    elif v==45: return da+db+1
                q=p-1; v=g[q]
                if v>44:
                    if v==46: g[q]=47; ap(q)
                    elif v==45: return da+db+1
                q=p+W; v=g[q]
                if v>44:
                    if v==46: g[q]=47; ap(q)
                    elif v==45: return da+db+1
                q=p-W; v=g[q]
                if v>44:
                    if v==46: g[q]=47; ap(q)
                    elif v==45: return da+db+1
            fb=nb; db+=1
    if not fa or not fb:
        return -1
    # decision
    open_est=N*(1.0-dens)
    mult=1.30 if dens>0.33 else 1.08 if dens>0.25 else 1.0
    Lest=max(man,da+db)*mult
    Vest=min(open_est,3.0*Lest*Lest*(1.0-dens))
    bit_cost=Lest*M*0.000000190 + M*0.0000038  # seconds approx: level + mask
    uni_cost=Vest*0.000215 + M*0.0000043
    frontier_min=min(len(fa),len(fb))
    if len(fa)*4<da or len(fb)*4<db:
        gl=list(g) if open_est>M//14 else g
        if len(fa)*4<da:
            return uni_a_cont(gl,W,fa,da,db)
        return uni_b_cont(gl,W,fb,db,da)
    if dens<0.34 and frontier_min>2 and bit_cost<uni_cost:
        return bitset_solve(m,W,s,e)
    gl=list(g) if Vest>M//14 else g
    if frontier_min<=2:
        if len(fa)<=len(fb):
            return uni_a_cont(gl,W,fa,da,db)
        return uni_b_cont(gl,W,fb,db,da)
    if dens>=0.42 or (dens>=0.20 and N>=250000 and min(R,C)*4>=max(R,C)):
        return bidir_cont(gl,W,fa,fb,da,db)
    return uni_a_cont(gl,W,fa,da,db)


def main():
    in_dir=os.environ.get('MAKEFUN_INPUT_DIR','/input')
    out_dir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
    name=None
    for fn in os.listdir(in_dir):
        if fn.endswith('.in'):
            name=fn
            break
    with open(os.path.join(in_dir,name),'rb') as fh:
        data=fh.read()
    answers=[]
    for chunk in data.split(b'\n\n'):
        if chunk.endswith(b'\n'):
            chunk=chunk[:-1]
        if not chunk:
            continue
        w=chunk.find(b'\n')+1
        if w==0:
            c=len(chunk); r=1; w=c+1
        else:
            c=w-1; r=(len(chunk)+1)//w
        m=chunk+b'\n'
        answers.append(str(solve_maze(m,w,r,c,m.find(b'S'),m.find(b'E'))))
    out_name=name[:-3]+'.out'
    with open(os.path.join(out_dir,out_name),'wb') as fh:
        fh.write(('\n'.join(answers)+'\n').encode())

if __name__=='__main__':
    main()

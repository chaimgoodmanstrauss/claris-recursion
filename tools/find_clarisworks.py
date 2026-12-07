import os,sys
root=os.path.expanduser('~/Archive'); hits=[]
skip={'.git','node_modules','Photos'}
for dp,dn,fn in os.walk(root):
    dn[:]=[d for d in dn if d not in skip and not d.endswith(('.app','.photoslibrary'))]
    for f in fn:
        p=os.path.join(dp,f)
        try:
            if os.path.getsize(p)>20_000_000: continue
            with open(p,'rb') as h: b=h.read(8)
        except Exception: continue
        if b[4:8]==b'BOBO': print(p,flush=True)

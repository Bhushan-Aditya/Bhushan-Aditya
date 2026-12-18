"""The same year as suminagashi. Every week with work is a drop of ink, sized by
its contributions. Each season has its own pool, and newer drops push older ones out."""
import math
INK=["#1f1f22","#34558b","#e8a0a6","#7f9f7c"]   # Sumi black, indigo, sakura, matcha
PAPER="#efe8d9"
def sheet(weeks,W=1200,H=440):
    t=[sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks][-52:]; C=[(170,250),(430,190),(690,270),(985,200)]; sh=[]
    def push(p,x,y,r):
        out=[]
        for a,b in p:
            dx,dy=a-x,b-y; k=math.sqrt(1+r*r/max(dx*dx+dy*dy,.01)); out.append((x+dx*k,y+dy*k))
        return out
    def drop(x,y,r,c,n=230):
        for s in sh: s[1]=push(s[1],x,y,r)
        sh.append([c,[(x+r*math.cos(i*math.tau/n),y+r*math.sin(i*math.tau/n)) for i in range(n)]])
    for i,n in enumerate(t):
        if not n: continue
        x,y=C[i//13]; x+=5*math.sin(i*2.1); y+=5*math.cos(i*1.7); r=34+9.5*math.sqrt(n)
        drop(x,y,r,INK[i%4]); drop(x,y,r*.72,PAPER)
    def wind(p):
        out=[]
        for x,y in p:
            x+=.55*(H/2-y)+34*math.sin(y/95+x/260); y+=30*math.sin(x/150+.4)+8*math.sin(x/61+y/120)
            for X,Y,R,z in ((215,120,120,2.6),(560,330,125,-2.4),(905,120,130,2.7),(1110,350,95,-2.2)):   # curls left by a fingertip
                dx,dy=x-X,y-Y; a=z*math.exp(-(dx*dx+dy*dy)/(R*R)); c,s=math.cos(a),math.sin(a); x,y=X+dx*c-dy*s,Y+dx*s+dy*c
            out.append((x,y))
        return out
    d=lambda p:"M"+"L".join(f"{x:.0f} {y:.0f}" if 0 else f"{x:.1f} {y:.1f}" for x,y in p)+"Z"
    body=""
    for c,p in sh:
        a,b=d(p),d(wind(p)); body+=f'<path fill="{c}" d="{b}"><animate attributeName="d" from="{a}" to="{b}" dur="5s" begin="0s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".4 0 .2 1"/></path>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{PAPER}"/>{body}</g></svg>',t

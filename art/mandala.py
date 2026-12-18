"""A mandala grown from a year of GitHub activity. One ring per month, oldest
in the middle. More active days = more petals, more contributions = longer ones."""
import math
from collections import OrderedDict
PAL=["#ff7f9a","#ffc45c","#6fd3c7","#8fb2ff","#ff9a5c","#c79bff"]
def months(days):
    m=OrderedDict()
    for d in days:
        q=m.setdefault(d["date"][:7],[0,0]); q[0]+=d["contributionCount"]; q[1]+=d["contributionCount"]>0
    return list(m.items())[-12:]
def mandala(days,W=1200,H=620):
    ms=months(days); cx,cy,R=836,310,440; raw=[.34+math.sqrt(t)/4.2 for _,(t,_) in ms]; k=(R-26)/sum(raw); r=26; o=[]; css=""
    f=lambda v:f"{v:.1f}"
    def ring(q,c,w,i,extra=""): return f'<circle r="{f(q)}" pathLength="1" class="s r{i}" stroke="{c}" stroke-width="{w}" {extra}/>'
    def petal(a,b,w,kind):
        L=b-a
        if kind==0: return f"M{f(a)} 0C{f(a+L*.25)} {f(-w)} {f(a+L*.7)} {f(-w)} {f(b)} 0C{f(a+L*.7)} {f(w)} {f(a+L*.25)} {f(w)} {f(a)} 0"
        if kind==1: return f"M{f(a)} {f(-w*.55)}C{f(a+L*.5)} {f(-w*1.25)} {f(b-L*.12)} {f(-w*.7)} {f(b)} 0C{f(b-L*.12)} {f(w*.7)} {f(a+L*.5)} {f(w*1.25)} {f(a)} {f(w*.55)}"
        return f"M{f(a)} {f(-w*.9)}C{f(b)} {f(-w)} {f(b)} {f(-w*.5)} {f(b)} 0C{f(b)} {f(w*.5)} {f(b)} {f(w)} {f(a)} {f(w*.9)}"
    for i,((name,(tot,act)),z) in enumerate(zip(ms,raw)):
        w=z*k; a,b=r,r+w; c=PAL[i%6]; c2=PAL[(i+2)%6]; s=.3+i*.55
        css+=f".r{i}{{animation-delay:{s:.2f}s}}.f{i}{{animation-delay:{s+1:.2f}s}}"
        n=8*max(1,round(2*math.pi*(a+w*.4)/(w*.8)*(.62+act/32)/8)) if tot else 8*max(2,round(a/26))
        if tot:
            pw=min(math.pi*(a+w*.45)/n*.98,w*.46); kind=(0,1,0,2)[i%4]; P=petal(a+2,b-3,pw,kind); Q=petal(a+w*.14,b-w*.28,pw*.52,0); g=""
            for j in range(n):
                t=f'transform="rotate({(j+(i%2)/2)*360/n:g})"'
                g+=f'<g {t}><path class="f f{i}" d="{P}" fill="{c}" fill-opacity=".2"/><path class="s r{i}" pathLength="1" d="{P}" stroke="{c}" stroke-width="2.4"/><path class="s r{i}" pathLength="1" d="{Q}" stroke="{c2}" stroke-width="1.6"/><circle class="f f{i}" cx="{f(a+w*.42)}" r="{f(min(4.2,pw*.2))}" fill="{c2}"/></g>'
                g+=f'<circle class="f f{i}" cx="{f(b-w*.13)}" r="{f(min(4,w*.07+1))}" fill="#fff3dc" transform="rotate({(j+.5+(i%2)/2)*360/n:g})"/>'
            o.append(g+ring(b,"#f2dfb8",1.6,i))
        else:
            o.append("".join(f'<circle class="f f{i}" cx="{f((a+b)/2)}" r="{f(min(3.4,w*.2))}" fill="{c}" transform="rotate({j*360/n:g})"/>' for j in range(n))+ring(b,"#f2dfb8",1.6,i))
        r=b
    o.append(f'<circle class="f f0" r="20" fill="#ffc45c"/><circle class="f f0" r="11" fill="#c8385a"/><circle class="f f0" r="4" fill="#fff3dc"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><style>.s{{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;animation:s 1.8s ease-in-out both}}@keyframes s{{from{{stroke-dashoffset:1;opacity:0}}5%{{opacity:1}}to{{stroke-dashoffset:0}}}}.f{{animation:f 1s ease-out both}}@keyframes f{{from{{opacity:0}}}}.m{{animation:t 240s linear infinite}}@keyframes t{{to{{transform:rotate(360deg)}}}}{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs><radialGradient id="b" cx="{cx/W:.3f}" cy=".5" r=".75"><stop stop-color="#2a2272"/><stop offset="1" stop-color="#100d35"/></radialGradient><linearGradient id="v"><stop stop-color="#100d35" stop-opacity=".97"/><stop offset=".35" stop-color="#100d35" stop-opacity=".9"/><stop offset=".56" stop-color="#100d35" stop-opacity="0"/></linearGradient><clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#b)"/><g transform="translate({cx} {cy})"><g class="m">{"".join(o)}</g></g><rect width="{W}" height="{H}" fill="url(#v)"/><g font-family="-apple-system,'Segoe UI',Helvetica,Arial,sans-serif" fill="#fff6e6"><text x="64" y="298" font-size="78" font-weight="800" letter-spacing="-3">Aditya</text><text x="64" y="374" font-size="78" font-weight="800" letter-spacing="-3">Bhushan</text></g></g></svg>'''

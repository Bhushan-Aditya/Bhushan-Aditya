"""The four illustrated sections: projects as objects, badges, medals, keyboard."""
import math
F="font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""; MONO="font-family=\"ui-monospace,Menlo,Consolas,monospace\""
INK="#1f1f22"
def T(x,y,s,z,c=INK,w=400,a="start",e=""): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}" {e}>{s}</text>'
def R(x,y,w,h,c,r=0,e=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
def svg(W,H,bg,body,css="",defs="",r=20):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" {F}><style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs><clipPath id="c"><rect width="{W}" height="{H}" rx="{r}"/></clipPath><filter id="s" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dy="7" stdDeviation="8" flood-opacity=".22"/></filter>{defs}</defs><g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</g></svg>'
# ---------- also built ----------
def ticket():
    b='<g filter="url(#s)" transform="rotate(-2 300 180)"><path d="M50 70h358a14 14 0 0028 0h114q12 0 12 12v196q0 12-12 12H436a14 14 0 00-28 0H50q-12 0-12-12V82q0-12 12-12z" fill="#fffdf8"/>'
    b+='<path d="M38 112V82q0-12 12-12h358a14 14 0 0028 0h114q12 0 12 12v30z" fill="#34558b"/>'+T(58,98,"REVENUE PILOT",18,"#fff",800,e='letter-spacing="2"')+T(548,98,"BOARDING PASS",11,"#fff",700,"end",'letter-spacing="1"')
    b+='<path d="M422 124V280" stroke="#c9c3b5" stroke-width="2.5" stroke-dasharray="3 8"/>'
    b+=T(58,182,"MAA",52,INK,800)+T(392,182,"BOM",52,INK,800,"end")+'<path d="M182 164H262" stroke="#b9b2a2" stroke-width="2" stroke-dasharray="5 6"/><g class="pl"><path d="M182 160l10-2 9-13h6l-4 13h12l5-6h5l-3 9 3 9h-5l-5-6h-12l4 13h-6l-9-13-10-2z" fill="#34558b"/></g>'
    b+=T(58,222,"Will it be late, and what does that cost?",16,"#5b574f")+T(58,262,"Python  ·  Spring Boot  ·  React",15,"#8a8578",600)
    b+=T(492,146,"STATUS",11,"#8a8578",700,"middle",'letter-spacing="1.5"')+R(440,158,104,36,INK,6)+f'<g class="o1">{T(492,182,"ON TIME",17,"#8fe0a0",700,"middle",MONO)}</g><g class="o2">{T(492,182,"DELAYED",17,"#ffb347",700,"middle",MONO)}</g>'
    b+="".join(R(446+x,212,w,52,INK) for x,w in ((0,3),(6,2),(11,5),(19,2),(24,3),(31,6),(40,2),(45,4),(53,2),(58,6),(67,3),(73,2),(79,5),(87,3)))+"</g>"
    return svg(600,360,"#cfe0f3",b,"@keyframes pl{0%{transform:translateX(0)}70%,100%{transform:translateX(44px)}}.pl{animation:pl 4s ease-in-out infinite alternate}@keyframes a{0%,46%{opacity:1}50%,96%{opacity:0}100%{opacity:1}}.o1{animation:a 5s infinite}.o2{opacity:0;animation:a 5s -2.5s infinite}")
def polaroid():
    b='<g filter="url(#s)"><path d="M70 120q0-22 22-22h32l14-26h92l14 26h32q22 0 22 22v130q0 20-20 20H90q-20 0-20-20z" fill="#fbf6ea"/><path d="M70 214h228v36q0 20-20 20H90q-20 0-20-20z" fill="#e9e0cd"/></g>'
    for i,c in enumerate(("#e8575a","#f39a3e","#f6cf4a","#63b26b","#4a86c9")): b+=R(172+i*5,70,5,30,c)
    b+='<circle cx="184" cy="168" r="55" fill="#2a2a30"/><circle cx="184" cy="168" r="43" fill="#111217"/><circle cx="184" cy="168" r="27" fill="#27335a"/><circle cx="184" cy="168" r="13" fill="#0a0c16"/><circle cx="172" cy="155" r="7" fill="#fff" opacity=".65"/>'
    b+=R(244,112,38,24,"#2a2a30",5)+R(248,116,30,16,"#cfe3ee",3,'class="fl"')+'<circle cx="98" cy="126" r="11" fill="#e8575a"/>'+R(96,284,176,7,"#2a2a30",3)+T(184,246,"Polaroid",20,"#6a6256",700,"middle")
    b+='<g filter="url(#s)" transform="rotate(7 440 180)">'+R(338,48,204,246,"#fffefb",4)+R(352,62,176,176,"#1b1a1d",2)+'<g class="dv"><rect x="352" y="62" width="176" height="176" fill="#f6b184"/><circle cx="470" cy="128" r="24" fill="#ffe9a8"/><path d="M352 186q44-40 88-12t88-18v82H352z" fill="#d9707a"/><path d="M352 212q50-26 96-8t80-10v44H352z" fill="#4a4a78"/></g>'+T(440,274,"it develops!",21,"#4a4650",500,"middle",'font-family="\'Bradley Hand\',\'Segoe Print\',\'Comic Sans MS\',cursive"')+"</g>"
    b+=T(70,330,"An instant camera for iPhone",17,"#6a4a3c",700)+T(530,330,"SwiftUI",15,"#8f6a58",600,"end")
    return svg(600,360,"#f8d9c0",b,"@keyframes dv{0%,12%{opacity:0}60%,92%{opacity:1}100%{opacity:0}}.dv{animation:dv 8s -5s ease-in infinite}@keyframes fl{0%,3%{fill:#fff}8%,100%{fill:#cfe3ee}}.fl{animation:fl 8s -5s infinite}")
def keypad():
    b='<g filter="url(#s)" transform="rotate(4 150 190)">'+R(52,26,196,370,"#2f4a3c",26)+R(70,48,160,104,"#c9dba0",8)+T(82,74,"PermitFlow",15,"#2c3a1c",700,e=MONO)+T(82,100,"Press 1 to",14,"#2c3a1c",400,e=MONO)+T(82,120,"book heavy",14,"#2c3a1c",400,e=MONO)+T(82,140,"machinery",14,"#2c3a1c",400,e=MONO)
    for i,k in enumerate("123456789*0#"):
        x=72+i%3*54; y=168+i//3*44; b+=f'<g class="{"k1" if k=="1" else ""}">'+R(x,y,48,36,"#f2c14e" if k=="1" else "#e9efe4",9)+T(x+24,y+25,k,19,"#24352b",700,"middle")+"</g>"
    b+="</g>"
    for i in range(3): b+=f'<path class="w" style="animation-delay:{i*.35}s" d="M{262+i*13} {62-i*7}q{14+i*5} {30+i*7} 0 {60+i*14}" fill="none" stroke="#2f6b4c" stroke-width="4" stroke-linecap="round"/>'
    b+=T(322,96,"PermitFlow IVR",27,"#1f3a2c",800)
    for i,s in enumerate(("No smartphone? No problem.","Farmers in the Nilgiris call in","and book heavy machinery","from any phone.")): b+=T(322,132+i*25,s,17,"#3a5a49",700 if i==0 else 400)
    b+='<g transform="translate(322 236)">'+R(0,0,238,34,"#2f6b4c",17)+T(119,23,"Nilgiri Impact Challenge winner",14,"#fff",700,"middle")+"</g>"+T(322,304,"FastAPI  ·  Twilio  ·  Supabase",15,"#5f8070",600)
    return svg(600,360,"#cfe6cf",b,"@keyframes k1{0%,80%,100%{transform:translateY(0)}86%,92%{transform:translateY(4px)}}.k1{animation:k1 2.6s infinite}@keyframes w{0%,20%{opacity:0}50%{opacity:1}100%{opacity:0}}.w{animation:w 2.6s infinite}")
def pulls():
    b=R(0,0,600,360,"#1b1830")+T(44,62,"swiftlang/sourcekit-lsp",23,"#fff",800)+T(44,90,"Swift's official language server. Three small fixes, all merged.",15.5,"#aaa4cf")
    for i,(n,t,p,m) in enumerate(((2571,"Use SymbolLink.destination directly",1,11),(2572,"Fix encoding error and typo",2,2),(2573,"Fix testEmptyActor to use an actor",1,1))):
        y=116+i*76; b+=f'<g class="r" style="animation-delay:{i*.35}s">'+R(44,y,512,62,"#292546",12)+f'<circle cx="76" cy="{y+31}" r="17" fill="#8957e5"/><g fill="none" stroke="#fff" stroke-width="2.2"><circle cx="70.500" cy="{y+23.5}" r="3"/><circle cx="70.500" cy="{y+38.5}" r="3"/><circle cx="82" cy="{y+33}" r="3"/><path d="M70.500 {y+27}v8M71.500 {y+27}q2 6 7.500 6"/></g>'+T(106,y+27,t,17,"#fff",700)+T(106,y+48,f"#{n}  ·  merged March 2026",13.5,"#9d97c4")+T(538,y+37,f'<tspan fill="#5fd38d">+{p}</tspan> <tspan fill="#ff8095">−{m}</tspan>',16,"#fff",700,"end",MONO)+"</g>"
    return svg(600,360,"#1b1830",b,"@keyframes r{from{transform:translateX(46px)}}.r{animation:r .7s ease-out both}")
# ---------- badges ----------
def badges():
    J=[("Zimmify","Jun–Aug 2026","FRONTEND + iOS","#e2725b",["Built features for","Namewick, a domain","name platform"]),
       ("Infosys","Mar 2026","iOS","#34558b",["Health app with","HealthKit and OCR.","Won Best Team"]),
       ("Boron Digital","Nov 2025–Jan 2026","REACT NATIVE","#7f9f7c",["Owned Sol AI's app,","through to its Play","Store release"]),
       ("Espyr","Jun–Aug 2025","BACKEND","#8a6bb8",["Schedulers, cron jobs","and APIs. Now called","SnapLearn"]),
       ("ERNET India","Jun–Jul 2025","AI CHATBOT","#d99a2b",["Helps schools and","universities register",".ac.in domains"])]
    art=[lambda c:R(34,24,112,52,"#fff",26)+T(90,58,".com",25,c,800,"middle")+f'<circle cx="50" cy="50" r="4" fill="{c}"/>',
         lambda c:f'<path d="M90 84Q44 56 44 36q0-18 20-18 17 0 26 14 9-14 26-14 20 0 20 18 0 20-46 48z" fill="#fff"/><path class="hb" pathLength="1" d="M28 48h36l8-14 12 30 10-22 6 6h52" fill="none" stroke="{c}" stroke-width="4.500" stroke-linejoin="round" stroke-linecap="round"/>',
         lambda c:R(62,8,56,86,"#fff",11)+R(68,18,44,62,c,4)+'<path d="M82 36l20 13-20 13z" fill="#fff"/><circle cx="90" cy="87" r="3" fill="#bbb"/>',
         lambda c:f'<circle cx="90" cy="50" r="39" fill="#fff"/><path d="M90 50V26" stroke="{c}" stroke-width="5" stroke-linecap="round"/><path class="hand" d="M90 50h20" stroke="{c}" stroke-width="5" stroke-linecap="round"/><circle cx="90" cy="50" r="5" fill="{c}"/>',
         lambda c:'<path d="M40 14h100q12 0 12 12v34q0 12-12 12H80L60 90V72H40q-12 0-12-12V26q0-12 12-12z" fill="#fff"/>'+T(90,51,".ac.in",24,c,800,"middle")]
    css="@keyframes sw{from{transform:rotate(-1.700deg)}to{transform:rotate(1.700deg)}}.b{animation:sw 3.6s ease-in-out infinite alternate}@keyframes hb{from{stroke-dashoffset:1}55%,to{stroke-dashoffset:0}}.hb{stroke-dasharray:1;animation:hb 2.2s linear infinite}@keyframes hn{to{transform:rotate(360deg)}}.hand{transform-origin:90px 50px;animation:hn 8s linear infinite}"
    b=""
    for i,(n,d,role,c,tx) in enumerate(J):
        cx=128+i*236; top=[132,168,140,176,146][i]; x=cx-105
        b+=f'<g class="b" style="transform-origin:{cx}px -60px;animation-delay:{-i*1.3:.1f}s"><path d="M{cx-34} -10L{cx-5} {top-14}M{cx+34} -10L{cx+5} {top-14}" stroke="{c}" stroke-width="13"/>'+R(cx-9,top-24,18,26,"#8d8f98",4)
        b+=f'<g filter="url(#s)">'+R(x,top,210,330,"#fffdf8",16)+f'<path d="M{x} {top+138}V{top+16}q0-16 16-16h178q16 0 16 16v122z" fill="{c}"/></g>'+R(cx-22,top+10,44,9,"#00000055",5)+f'<g transform="translate({x+15} {top+28})">{art[i](c)}</g>'
        b+=T(cx,top+174,n,25,INK,800,"middle")+T(cx,top+197,d,15.5,"#7d776b",500,"middle")+T(cx,top+224,role,13,c,800,"middle",'letter-spacing="1.500"')
        for k,s in enumerate(tx): b+=T(cx,top+256+k*22,s,17.5,"#45423c",400,"middle")
        b+="</g>"
    return svg(1200,540,"#efe8d9",b,css)
# ---------- medals ----------
def wins():
    M=[("Swift Student Challenge","2026","Apple picked Umbra","#ffc45c","#ff7f9a",12,"shadow"),("Swift Student Challenge","2025","Apple picked Cosmo","#8fb2ff","#ffc45c",10,"planet"),("Best Overall App","App Fair 2026","Kalaa Studio","#ff7f9a","#6fd3c7",16,"flower"),
       ("Nilgiri Impact Challenge","2026 winner","PermitFlow IVR","#6fd3c7","#ffc45c",14,"phone"),("Best Team","Infosys 2026","Scrum Master, team of 10","#ff9a5c","#8fb2ff",10,"team"),("Certified three times","AWS Associate ×2","and Swift Associate","#c79bff","#6fd3c7",12,"cloud")]
    G={"shadow":'<circle r="15" fill="#15123f"/><circle cx="-5" cy="-5" r="13" fill="#fff3dc"/>',"planet":'<circle r="11" fill="#fff3dc"/><ellipse rx="20" ry="6" fill="none" stroke="#15123f" stroke-width="3" transform="rotate(-20)"/>',
       "flower":"".join(f'<ellipse cy="-9" rx="4.500" ry="9" fill="#fff3dc" transform="rotate({k*60})"/>' for k in range(6))+'<circle r="4" fill="#c8385a"/>',
       "phone":'<path d="M-14-9q4-7 8-5l4 8-5 4q3 7 9 10l5-5 8 5q1 5-6 8-10 1-18-8T-14-9z" fill="#15123f"/>',"team":'<g fill="#15123f"><circle cx="-11" cy="-4" r="5"/><circle cx="11" cy="-4" r="5"/><circle cy="-8" r="6"/><path d="M-20 12q0-11 9-11t9 11zM2 12q0-11 9-11t9 11z"/><path d="M-10 14q0-14 10-14t10 14z"/></g>',
       "cloud":'<path d="M-13 9q-9-1-8-9t10-8q4-9 13-6 7 2 7 9 10 0 9 8-1 6-8 6z" fill="#15123f"/>'}
    b=""
    for i,(t,s1,s2,c,c2,n,g) in enumerate(M):
        cx=116+i%3*392; cy=142+i//3*258
        b+=f'<path d="M{cx-34} {cy+48}l-12 70 24-13 14 22 8-66zM{cx+34} {cy+48}l12 70-24-13-14 22-8-66z" fill="{c2}" opacity=".9"/><g transform="translate({cx} {cy})"><g class="m" style="animation-duration:{50+i*7}s;animation-direction:{"reverse" if i%2 else "normal"}"><circle r="62" fill="#15123f"/>'
        for k in range(n): b+=f'<g transform="rotate({k*360/n:g})"><path d="M0-40C-17-54-13-74 0-86C13-74 17-54 0-40z" fill="{c}"/><path d="M0-48C-7-56-6-66 0-74C6-66 7-56 0-48z" fill="#15123f" opacity=".55"/><circle cy="-58" r="3" fill="#fff3dc"/></g><circle cy="-83" r="2.800" fill="#fff3dc" transform="rotate({(k+.5)*360/n:g})"/>'
        b+=f'</g><circle r="45" fill="#15123f"/><circle r="41" fill="none" stroke="{c2}" stroke-width="2.500" stroke-dasharray="1 7" stroke-linecap="round"/><circle r="33" fill="{c}"/>{G[g]}</g>'
        w=t.split(" ") ; l1,l2=(" ".join(w[:2])," ".join(w[2:])) if len(w)>2 else (t,"")
        if t.startswith("Certified"): l1,l2="Certified","three times"
        if t=="Best Overall App": l1,l2="Best Overall","App"
        x=cx+104; y=cy-(26 if l2 else 12)
        b+=T(x,y,l1,23,"#fff6e6",800)+(T(x,y+27,l2,23,"#fff6e6",800) if l2 else ""); y+=27 if l2 else 0
        b+=T(x,y+29,s1,17,c,700)+T(x,y+52,s2,16,"#b9b3e0")
    return svg(1200,560,"url(#n)",b,"@keyframes t{to{transform:rotate(360deg)}}.m{animation:t 60s linear infinite}",'<radialGradient id="n" r=".9"><stop stop-color="#2a2272"/><stop offset="1" stop-color="#100d35"/></radialGradient>')
# ---------- keyboard ----------
def keys():
    C={"l":("#d5c4ff","#9d82e0"),"m":("#ffc3d4","#e0829d"),"w":("#b9d4ff","#7097da"),"d":("#c4eaae","#82b866"),"a":("#ffdf9a","#dcaa4c")}
    rows=[[("Swift","l"),("TypeScript","l"),("JavaScript","l"),("Python","l"),("Java","l"),("SQL","l")],[("SwiftUI","m"),("UIKit","m"),("React Native","m"),("SceneKit","m"),("Metal","m"),("React","w")],[("Spring Boot","w"),("FastAPI","w"),("Supabase","d"),("PostgreSQL","d"),("Firebase","d")],[("AWS","d"),("Git","a"),("coffee","s"),("Figma","a"),("Blender","a")]]
    W,x0,g=1200,74,12; inner=W-2*x0; css=""; b='<g filter="url(#s)">'+R(40,42,1120,446,"#4b3a8c",34)+R(40,34,1120,440,"#f6efff",34)+"</g>"+R(60,54,1080,400,"#ded0fa",22); n=0
    order=[0,9,14,18,3,11,16,6,20,12,1,8,21,4,13,19,7,2,15,10,5,17]
    for r,row in enumerate(rows):
        wt=[len(k)*13+58 if k!="coffee" else 420 for k,_ in row]; f=(inner-g*(len(row)-1))/sum(wt); x=x0
        for (k,c),w in zip(row,wt):
            w=w*f; y=68+r*94; t,s=C.get(c,("#fffaf2","#cdbfae")); d=order.index(n)*.55
            b+=R(f"{x:.1f}",y+9,f"{w:.1f}",74,s,14)+f'<g class="k" style="animation-delay:{d:.2f}s">'+R(f"{x:.1f}",y,f"{w:.1f}",72,t,14)+R(f"{x+7:.1f}",y+5,f"{w-14:.1f}",56,"#fff",11,'opacity=".38"')+T(f"{x+w/2:.1f}",y+42,k,23 if len(k)<12 else 21,"#2b2233",700,"middle")+"</g>"; x+=w+g; n+=1
    css=f"@keyframes k{{0%{{transform:translateY(0)}}.7%,1.6%{{transform:translateY(8px)}}2.600%,100%{{transform:translateY(0)}}}}.k{{animation:k {22*.55:.1f}s infinite}}"
    return svg(1200,520,"#8f78d8",b,css)
def write(o):
    for n,f in dict(ticket=ticket,polaroid=polaroid,keypad=keypad,pulls=pulls,badges=badges,wins=wins,keys=keys).items(): open(f"{o}/{n}.svg","w").write(f())

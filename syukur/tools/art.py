"""Flat-illustration SVG parts for the SYUKUR film. Every part is drawn around a local
origin and placed by an outer static <g transform>, with an inner <g id> left free for GSAP."""

C = dict(
    cream="#FFF4E0", ink="#1D2B36", teal="#13534F", teal2="#1E7A70", gold="#F2B33D",
    gold2="#FFD27A", coral="#E8664A", sage="#9CC9A6", sage2="#6FA77F", sky="#E3F0F4",
    night="#10233F", night2="#1B3560", skin="#F1C79E", skin2="#C98F63", red="#D94A3D",
    plum="#2C2238", white="#FFFFFF", grey="#B9C2C9", brown="#8A5A3B", blue="#4F8FC0",
)


LM = "\x00"  # layer marker: build.py splits the scene art on it


def place(inner_id, x, y, body, s=1.0, rot=0, cls="", oy=0):
    """An animatable layer: a full-frame <div> holding one SVG; GSAP transforms the div,
    whose CSS transform-origin is the placement point (plus oy)."""
    c = f" {cls}" if cls else ""
    r = f" rotate({rot})" if rot else ""
    return (f'{LM}<div id="{inner_id}" class="layer{c}" style="transform-origin:{x}px {y+oy}px">'
            f'<svg class="art" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">'
            f'<g transform="translate({x},{y}) scale({s}){r}"><g class="bob">{body}</g></g></svg></div>{LM}')


def layer_html(html):
    return f"{LM}{html}{LM}"


def person(shirt=C["coral"], pants=C["ink"], head="kopiah", pose="stand", hijab=C["teal2"]):
    sk = C["skin"]
    legs = (f'<rect x="-34" y="-152" width="30" height="150" rx="15" fill="{pants}"/>'
            f'<rect x="4" y="-152" width="30" height="150" rx="15" fill="{pants}"/>'
            f'<ellipse cx="-22" cy="-4" rx="26" ry="11" fill="{C["ink"]}"/>'
            f'<ellipse cx="22" cy="-4" rx="26" ry="11" fill="{C["ink"]}"/>')
    body = f'<path d="M-64,-140 Q-70,-292 0,-296 Q70,-292 64,-140 Z" fill="{shirt}"/>'
    arm = 'fill="none" stroke="{c}" stroke-width="26" stroke-linecap="round"'.format(c=shirt)
    hand = lambda x, y: f'<circle cx="{x}" cy="{y}" r="15" fill="{sk}"/>'
    arms = {
        "stand": f'<path d="M-58,-268 Q-84,-205 -74,-150" {arm}/>{hand(-74,-146)}'
                 f'<path d="M58,-268 Q84,-205 74,-150" {arm}/>{hand(74,-146)}',
        "doa": f'<path d="M-58,-268 Q-96,-214 -46,-212" {arm}/><path d="M58,-268 Q96,-214 46,-212" {arm}/>'
               f'<ellipse cx="-34" cy="-220" rx="20" ry="13" fill="{sk}" transform="rotate(-25 -34 -220)"/>'
               f'<ellipse cx="34" cy="-220" rx="20" ry="13" fill="{sk}" transform="rotate(25 34 -220)"/>',
        "fold": f'<path d="M-58,-268 Q-46,-214 8,-232" {arm}/><path d="M58,-268 Q46,-214 -8,-232" {arm}/>'
                f'{hand(6,-234)}',
        "hug": f'<path d="M-58,-268 Q-36,-222 -6,-254" {arm}/><path d="M58,-268 Q36,-222 6,-254" {arm}/>'
               f'<path d="M0,-238 C-22,-262 -40,-236 0,-212 C40,-236 22,-262 0,-238Z" fill="{C["red"]}"/>',
        "look": f'<path d="M-52,-270 Q10,-300 34,-330" {arm}/><path d="M56,-266 Q86,-300 64,-332" {arm}/>'
                f'<rect x="26" y="-372" width="34" height="46" rx="10" fill="{C["ink"]}"/>'
                f'<rect x="58" y="-372" width="34" height="46" rx="10" fill="{C["ink"]}"/>'
                f'<circle cx="43" cy="-374" r="11" fill="{C["blue"]}"/><circle cx="75" cy="-374" r="11" fill="{C["blue"]}"/>',
        "give": f'<path d="M-58,-268 Q-84,-205 -74,-150" {arm}/>{hand(-74,-146)}'
                f'<path d="M58,-268 Q112,-236 138,-236" {arm}/>{hand(140,-236)}',
        "carry": f'<path d="M-58,-268 Q-92,-330 -56,-372" {arm}/><path d="M58,-268 Q92,-330 56,-372" {arm}/>',
        "up": f'<path d="M-58,-268 Q-84,-205 -74,-150" {arm}/>{hand(-74,-146)}'
              f'<path d="M58,-268 Q104,-320 112,-380" {arm}/>{hand(112,-384)}',
    }[pose]
    neck = f'<rect x="-13" y="-312" width="26" height="24" fill="{sk}"/>'
    if head == "tudung":
        hd = (f'<path d="M-60,-326 Q-76,-250 -66,-226 L66,-226 Q76,-250 60,-326 Z" fill="{hijab}"/>'
              f'<circle cx="0" cy="-344" r="54" fill="{hijab}"/>'
              f'<ellipse cx="0" cy="-338" rx="34" ry="38" fill="{sk}"/>')
        neck = ""
    else:
        hd = (f'<circle cx="0" cy="-346" r="46" fill="{sk}"/>'
              f'<path d="M-44,-362 Q-40,-404 0,-406 Q40,-404 44,-362 Z" fill="{C["ink"]}"/>'
              if head == "hair" else
              f'<circle cx="0" cy="-346" r="46" fill="{sk}"/>'
              f'<rect x="-42" y="-404" width="84" height="38" rx="10" fill="{C["white"]}"/>'
              f'<rect x="-42" y="-378" width="84" height="8" fill="#E6DCC8"/>')
    if pose == "carry":
        return legs + body + neck + hd + arms
    return legs + body + arms + neck + hd


def child(shirt=C["gold"], head="hair"):
    return f'<g transform="scale(0.62)">{person(shirt=shirt, head=head)}</g>'


def house(wall=C["white"], roof=C["coral"], big=False, door=C["teal2"]):
    if big:
        return (f'<rect x="-170" y="-330" width="340" height="330" rx="8" fill="{wall}"/>'
                f'<path d="M-205,-330 L0,-470 L205,-330 Z" fill="{roof}"/>'
                f'<rect x="-30" y="-120" width="60" height="120" rx="6" fill="{door}"/>'
                + "".join(f'<rect x="{x}" y="{y}" width="64" height="58" rx="6" fill="{C["sky"]}" stroke="{C["ink"]}" stroke-width="5"/>'
                          for x in (-130, 66) for y in (-290, -190))
                + f'<rect x="-32" y="-290" width="64" height="58" rx="6" fill="{C["gold2"]}" stroke="{C["ink"]}" stroke-width="5"/>')
    return (f'<rect x="-120" y="-200" width="240" height="200" rx="8" fill="{wall}"/>'
            f'<path d="M-150,-200 L0,-310 L150,-200 Z" fill="{roof}"/>'
            f'<rect x="-26" y="-96" width="52" height="96" rx="6" fill="{door}"/>'
            f'<rect x="-94" y="-150" width="50" height="46" rx="6" fill="{C["sky"]}" stroke="{C["ink"]}" stroke-width="5"/>'
            f'<rect x="44" y="-150" width="50" height="46" rx="6" fill="{C["sky"]}" stroke="{C["ink"]}" stroke-width="5"/>')


def car(col=C["red"]):
    return (f'<path d="M-170,-40 Q-170,-90 -120,-96 L-80,-150 Q-70,-162 -50,-162 L60,-162 Q80,-162 92,-148 L130,-96 Q170,-92 172,-50 L172,-40 Q172,-24 156,-24 L-156,-24 Q-170,-24 -170,-40Z" fill="{col}"/>'
            f'<path d="M-66,-142 L-40,-142 L-40,-100 L-100,-100 Z M-24,-142 L54,-142 Q66,-142 74,-130 L96,-100 L-24,-100 Z" fill="{C["sky"]}"/>'
            f'<circle cx="-100" cy="-24" r="34" fill="{C["ink"]}"/><circle cx="-100" cy="-24" r="14" fill="{C["grey"]}"/>'
            f'<circle cx="104" cy="-24" r="34" fill="{C["ink"]}"/><circle cx="104" cy="-24" r="14" fill="{C["grey"]}"/>')


def coins(n=4):
    out = ""
    for i in range(n):
        y = -i * 22
        out += (f'<ellipse cx="0" cy="{y}" rx="56" ry="20" fill="#D9951F"/>'
                f'<rect x="-56" y="{y-14}" width="112" height="14" fill="#D9951F"/>'
                f'<ellipse cx="0" cy="{y-14}" rx="56" ry="20" fill="{C["gold"]}"/>')
    return out


def gift(col=C["coral"], rib=C["gold"], w=150):
    h = w * 0.8
    return (f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="10" fill="{col}"/>'
            f'<rect x="{-w/2-10}" y="{-h-34}" width="{w+20}" height="40" rx="10" fill="{col}" stroke="{C["ink"]}" stroke-opacity="0.15" stroke-width="4"/>'
            f'<rect x="-13" y="{-h-34}" width="26" height="{h+34}" fill="{rib}"/>'
            f'<path d="M0,{-h-34} C-50,{-h-90} -70,{-h-40} 0,{-h-34} C70,{-h-40} 50,{-h-90} 0,{-h-34}Z" fill="{rib}"/>')


def heart(col=C["red"], s=1):
    return f'<path transform="scale({s})" d="M0,30 C-70,-20 -60,-80 -18,-80 C-4,-80 0,-66 0,-58 C0,-66 4,-80 18,-80 C60,-80 70,-20 0,30Z" fill="{col}"/>'


def bowl():
    return (f'<path d="M-90,-40 Q-90,40 0,40 Q90,40 90,-40 Z" fill="{C["teal2"]}"/>'
            f'<path d="M-82,-40 Q-70,-100 0,-104 Q70,-100 82,-40 Z" fill="{C["white"]}"/>'
            f'<rect x="-96" y="-46" width="192" height="14" rx="7" fill="{C["teal"]}"/>'
            + "".join(f'<path d="M{x},-118 q-14,-20 0,-40 q14,-20 0,-40" fill="none" stroke="{C["grey"]}" stroke-width="7" stroke-linecap="round"/>' for x in (-30, 0, 30)))


def family():
    return (f'<g transform="translate(-70,0) scale(0.5)">{person(shirt=C["teal2"])}</g>'
            f'<g transform="translate(70,0) scale(0.5)">{person(shirt=C["coral"], head="tudung", hijab=C["gold"])}</g>'
            f'<g transform="translate(0,0) scale(0.32)">{person(shirt=C["sage2"], head="hair")}</g>')


def cloud(col=C["white"], s=1):
    return (f'<g transform="scale({s})"><circle cx="-60" cy="0" r="46" fill="{col}"/><circle cx="0" cy="-26" r="62" fill="{col}"/>'
            f'<circle cx="64" cy="0" r="48" fill="{col}"/><rect x="-106" y="0" width="216" height="46" rx="23" fill="{col}"/></g>')


def storm(bid):
    return (cloud("#4A3F57", 1.6)
            + f'<path id="{bid}" d="M-10,60 L-60,170 L-10,170 L-40,280 L60,130 L6,130 L36,60Z" fill="{C["gold"]}"/>'
            + "".join(f'<path d="M{x},{80+(i%2)*20} l-18,46" stroke="#8FA7C9" stroke-width="7" stroke-linecap="round"/>' for i, x in enumerate((-140, -100, 80, 120, 160))))


def crescent(col=C["gold2"], r=70):
    return f'<path d="M0,{-r} A{r},{r} 0 1,0 0,{r} A{r*0.78},{r*0.82} 0 1,1 0,{-r} Z" fill="{col}"/>'


def star4(col=C["gold2"], r=16):
    return f'<path d="M0,{-r} Q{r*0.18},{-r*0.18} {r},0 Q{r*0.18},{r*0.18} 0,{r} Q{-r*0.18},{r*0.18} {-r},0 Q{-r*0.18},{-r*0.18} 0,{-r}Z" fill="{col}"/>'


def lantern():
    return (f'<line x1="0" y1="-260" x2="0" y2="-120" stroke="{C["gold"]}" stroke-width="5"/>'
            f'<path d="M-30,-120 L30,-120 L22,-104 L-22,-104Z" fill="{C["gold"]}"/>'
            f'<path d="M-40,-104 Q-58,-40 -30,20 L30,20 Q58,-40 40,-104Z" fill="{C["gold"]}"/>'
            f'<path d="M-24,-90 Q-36,-40 -18,8 L18,8 Q36,-40 24,-90Z" fill="#FFE9A8"/>'
            f'<path d="M-22,20 L22,20 L14,40 L-14,40Z" fill="{C["gold"]}"/>')


def rehal():
    return (f'<path d="M-150,0 L150,-170 M150,0 L-150,-170" stroke="{C["brown"]}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M-170,-150 Q-90,-196 0,-160 Q90,-196 170,-150 L170,-128 Q90,-170 0,-136 Q-90,-170 -170,-128Z" fill="{C["teal2"]}"/>'
            f'<path d="M-160,-152 Q-86,-192 -4,-160 L-4,-178 Q-86,-212 -160,-172Z M160,-152 Q86,-192 4,-160 L4,-178 Q86,-212 160,-172Z" fill="{C["cream"]}"/>')


def sajadah():
    return (f'<rect x="-150" y="-30" width="300" height="60" rx="8" fill="{C["teal2"]}"/>'
            f'<rect x="-136" y="-20" width="272" height="40" rx="6" fill="none" stroke="{C["gold"]}" stroke-width="5"/>'
            f'<path d="M100,-16 Q118,-30 130,-16 L130,16 L100,16Z" fill="{C["gold"]}"/>')


def scale_beam(left, right):
    """Balance: returns (post, beam). Post's origin is its foot; beam's origin is the pivot,
    420 units above the foot."""
    post = (f'<rect x="-14" y="-420" width="28" height="420" rx="10" fill="{C["ink"]}"/>'
            f'<path d="M-110,0 L110,0 L80,-40 L-80,-40Z" fill="{C["ink"]}"/>')
    pan = lambda x, cont: (f'<g transform="translate({x},0)"><line x1="-70" y1="140" x2="0" y2="0" stroke="{C["ink"]}" stroke-width="5"/>'
                           f'<line x1="70" y1="140" x2="0" y2="0" stroke="{C["ink"]}" stroke-width="5"/>'
                           f'<path d="M-100,140 Q0,200 100,140Z" fill="{C["gold"]}"/>'
                           f'<g transform="translate(0,138)">{cont}</g></g>')
    beam = (f'<rect x="-260" y="-12" width="520" height="24" rx="12" fill="{C["ink"]}"/>'
            f'<circle cx="0" cy="0" r="26" fill="{C["gold"]}"/>' + pan(-250, left) + pan(250, right))
    return post, beam


def globe():
    return (f'<circle cx="0" cy="0" r="220" fill="{C["blue"]}"/>'
            f'<path d="M-150,-120 Q-90,-170 -40,-130 Q-10,-90 -60,-60 Q-120,-40 -150,-120Z M20,-170 Q90,-180 140,-120 Q160,-60 110,-50 Q60,-90 20,-170Z '
            f'M-120,30 Q-60,10 -30,60 Q-20,130 -80,160 Q-140,120 -120,30Z M40,20 Q120,0 170,60 Q150,140 70,150 Q30,90 40,20Z" fill="{C["sage"]}"/>'
            f'<circle cx="0" cy="0" r="220" fill="none" stroke="{C["ink"]}" stroke-opacity="0.18" stroke-width="10"/>')


def hourglass():
    return (f'<rect x="-80" y="-250" width="160" height="22" rx="8" fill="{C["brown"]}"/><rect x="-80" y="-22" width="160" height="22" rx="8" fill="{C["brown"]}"/>'
            f'<path d="M-62,-228 L62,-228 Q60,-160 8,-125 Q60,-90 62,-22 L-62,-22 Q-60,-90 -8,-125 Q-60,-160 -62,-228Z" fill="{C["sky"]}" stroke="{C["ink"]}" stroke-width="5"/>'
            f'<path d="M-40,-200 L40,-200 Q30,-160 0,-140 Q-30,-160 -40,-200Z" fill="{C["gold"]}"/>'
            f'<path d="M-46,-26 Q0,-80 46,-26Z" fill="{C["gold"]}"/>')


def gate():
    return (f'<circle cx="0" cy="-200" r="230" fill="{C["gold2"]}" opacity="0.35"/>'
            f'<path d="M-130,0 L-130,-230 Q-130,-370 0,-390 Q130,-370 130,-230 L130,0Z" fill="{C["white"]}"/>'
            f'<path d="M-96,0 L-96,-220 Q-96,-330 0,-346 Q96,-330 96,-220 L96,0Z" fill="{C["gold2"]}"/>'
            f'<path d="M-130,0 L-160,0 L-160,-240 Q-160,-400 0,-420 Q160,-400 160,-240 L160,0 L130,0 L130,-230 Q130,-370 0,-390 Q-130,-370 -130,-230Z" fill="{C["teal2"]}"/>'
            + cloud(C["white"], 0.9).replace("<g ", '<g transform="translate(-160,10)" ', 1)
            + f'<g transform="translate(170,16)">{cloud(C["white"], 0.8)}</g>')


def rays(col=C["gold2"], n=16, r=700, op=0.35):
    out = ""
    for i in range(n):
        out += f'<path d="M0,0 L{r},-46 L{r},46Z" fill="{col}" transform="rotate({i*360/n})"/>'
    return f'<g opacity="{op}">{out}</g>'


def boulder():
    return (f'<path d="M-110,-20 Q-130,-130 -40,-170 Q60,-200 110,-120 Q150,-40 90,0 Q0,30 -110,-20Z" fill="#7C7F8C"/>'
            f'<path d="M-60,-120 Q-20,-150 30,-130" stroke="#5E6170" stroke-width="10" fill="none" stroke-linecap="round"/>')


def hills(c1, c2, y=1330):
    return (f'<path d="M0,{y+40} Q270,{y-60} 560,{y+30} Q820,{y+110} 1080,{y-10} L1080,1920 L0,1920Z" fill="{c1}"/>'
            f'<path d="M0,{y+170} Q300,{y+70} 600,{y+170} Q860,{y+250} 1080,{y+150} L1080,1920 L0,1920Z" fill="{c2}"/>')


def fence(x0, x1, y, col=C["white"]):
    out = f'<rect x="{x0}" y="{y-150}" width="{x1-x0}" height="16" fill="{col}"/><rect x="{x0}" y="{y-80}" width="{x1-x0}" height="16" fill="{col}"/>'
    x = x0
    while x <= x1 - 30:
        out += f'<path d="M{x},{y} L{x},{y-170} L{x+15},{y-190} L{x+30},{y-170} L{x+30},{y}Z" fill="{col}"/>'
        x += 46
    return out


def tree(col=C["sage2"]):
    return (f'<rect x="-14" y="-140" width="28" height="140" rx="8" fill="{C["brown"]}"/>'
            f'<circle cx="0" cy="-190" r="80" fill="{col}"/><circle cx="-56" cy="-150" r="52" fill="{col}"/><circle cx="56" cy="-150" r="52" fill="{col}"/>')


def thought(content):
    return (f'<circle cx="-150" cy="150" r="14" fill="{C["white"]}"/><circle cx="-112" cy="104" r="22" fill="{C["white"]}"/>'
            f'<ellipse cx="0" cy="0" rx="150" ry="110" fill="{C["white"]}"/>{content}')


# small HTML icons (viewBox -100 -100 200 200)
def icon(body, vb="-100 -140 200 200"):
    return f'<svg viewBox="{vb}" width="150" height="150">{body}</svg>'


# ---------------------------------------------------------------- infographic icons (no people)
def eye(open_=True, iris=C["teal2"]):
    if not open_:
        return (f'<path d="M-120,0 Q0,90 120,0" fill="none" stroke="{C["ink"]}" stroke-width="16" stroke-linecap="round"/>'
                + "".join(f'<path d="M{x},{y} l{dx},{dy}" stroke="{C["ink"]}" stroke-width="12" stroke-linecap="round"/>'
                          for x, y, dx, dy in ((-80, 30, -20, 34), (-28, 44, -6, 38), (28, 44, 6, 38), (80, 30, 20, 34))))
    return (f'<path d="M-130,0 Q0,-120 130,0 Q0,120 -130,0Z" fill="{C["white"]}" stroke="{C["ink"]}" stroke-width="12"/>'
            f'<circle cx="18" cy="0" r="52" fill="{iris}"/><circle cx="18" cy="0" r="24" fill="{C["ink"]}"/>'
            f'<circle cx="34" cy="-16" r="10" fill="{C["white"]}"/>')


def binoculars():
    return (f'<rect x="-150" y="-70" width="120" height="150" rx="40" fill="{C["ink"]}"/>'
            f'<rect x="30" y="-70" width="120" height="150" rx="40" fill="{C["ink"]}"/>'
            f'<rect x="-40" y="-40" width="80" height="60" rx="14" fill="#2E3E4E"/>'
            f'<circle cx="-90" cy="60" r="50" fill="{C["blue"]}" stroke="{C["ink"]}" stroke-width="12"/>'
            f'<circle cx="90" cy="60" r="50" fill="{C["blue"]}" stroke="{C["ink"]}" stroke-width="12"/>'
            f'<circle cx="-105" cy="45" r="13" fill="{C["white"]}" opacity="0.8"/><circle cx="75" cy="45" r="13" fill="{C["white"]}" opacity="0.8"/>')


def mosque(col=C["teal2"], dome=C["gold"]):
    return (f'<rect x="-120" y="-150" width="240" height="150" rx="10" fill="{col}"/>'
            f'<path d="M-95,-150 Q-95,-290 0,-300 Q95,-290 95,-150Z" fill="{dome}"/>'
            f'<rect x="-4" y="-345" width="8" height="50" fill="{dome}"/>'
            f'<g transform="translate(0,-360)">{crescent(dome, 18)}</g>'
            f'<rect x="150" y="-260" width="44" height="260" rx="8" fill="{col}"/><path d="M146,-260 L172,-310 L198,-260Z" fill="{dome}"/>'
            f'<path d="M-30,0 L-30,-70 Q0,-105 30,-70 L30,0Z" fill="{C["cream"]}"/>'
            + "".join(f'<path d="M{x},-90 L{x},-120 Q{x+15},-138 {x+30},-120 L{x+30},-90Z" fill="{C["cream"]}"/>' for x in (-95, 65)))


def two_hearts():
    return (f'<g transform="translate(-38,10) scale(1.05) rotate(-12)">{heart(C["coral"])}</g>'
            f'<g transform="translate(40,-4) scale(0.95) rotate(12)">{heart(C["red"])}</g>')


def heart_half(side, col=C["red"]):
    if side == "L":
        return f'<path d="M0,30 C-70,-20 -60,-80 -18,-80 C-4,-80 0,-66 0,-58 L-12,-30 L6,-8 L-10,12Z" fill="{col}"/>'
    return f'<path d="M0,-58 C0,-66 4,-80 18,-80 C60,-80 70,-20 0,30 L10,12 L-6,-8 L12,-30Z" fill="{col}"/>'


def check_badge(col=C["gold"]):
    return (f'<circle r="150" fill="{col}"/><circle r="122" fill="none" stroke="{C["white"]}" stroke-width="10" stroke-dasharray="14 12"/>'
            f'<path d="M-62,4 L-16,50 L70,-52" fill="none" stroke="{C["white"]}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>')


def pin(col=C["coral"]):
    return (f'<path d="M0,0 C-10,-26 -44,-50 -44,-86 A44,44 0 1,1 44,-86 C44,-50 10,-26 0,0Z" fill="{col}"/>'
            f'<circle cx="0" cy="-86" r="17" fill="{C["white"]}"/>')


def emblem():
    return (f'<circle r="190" fill="{C["gold2"]}" opacity="0.25"/><circle r="150" fill="{C["teal2"]}" stroke="{C["gold"]}" stroke-width="12"/>'
            f'<g transform="translate(-22,0)">{crescent(C["gold"], 92)}</g><g transform="translate(58,-40)">{star4(C["gold2"], 34)}</g>')

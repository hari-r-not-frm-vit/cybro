import random

def html(cols=38):
    r = random.Random(7)
    out = []
    for i in range(cols):
        left = i * 100 / cols + r.uniform(0, 1.5)
        dur = r.uniform(9, 22)
        delay = -r.uniform(0, dur)
        txt = "<br>".join(r.choice("01") for _ in range(r.randint(22, 40)))
        size = r.choice([12, 14, 16])
        cls = "rn r" if r.random() < 0.35 else "rn"
        out.append(f'<div class="{cls}" style="left:{left:.1f}%;'
                   f'animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s;'
                   f'font-size:{size}px">{txt}</div>')
    return '<div class="rain" aria-hidden="true">' + "".join(out) + "</div>"

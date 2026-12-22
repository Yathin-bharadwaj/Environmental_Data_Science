from pathlib import Path
from html import escape

def chart(title, xlabel, ylabel, series, kind="line", filename="plot.svg"):
    """Save a simple SVG chart. Each series is a (label, [(x, y), ...]) pair."""
    points = [p for _, values in series for p in values]
    xs, ys = zip(*points)
    xmin, xmax = min(xs), max(xs)
    ymin, ymax = min(ys), max(ys)
    if kind == "bar":
        ymin = min(0, ymin)
    if xmin == xmax: xmax = xmin + 1
    if ymin == ymax: ymax = ymin + 1
    pad = (ymax - ymin) * .08
    ymax += pad
    if kind != "bar": ymin -= pad
    left, top, width, height = 92, 62, 588, 300
    X = lambda x: left + (x-xmin)/(xmax-xmin)*width
    Y = lambda y: top + height - (y-ymin)/(ymax-ymin)*height
    colors = ["#087e8b", "#b45b24", "#6952a3", "#387341"]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="740" height="460" viewBox="0 0 740 460">',
             '<rect width="740" height="460" fill="white"/>']
    def label(x,y,s,size=12,anchor="middle",extra=""):
        parts.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}" fill="#263442" {extra}>{escape(str(s))}</text>')
    label(370,30,title,20)
    for i in range(6):
        y = ymin + (ymax-ymin)*i/5
        py = Y(y)
        parts.append(f'<path d="M{left} {py}h{width}" stroke="#dce3e8"/>')
        label(left-10,py+4,f"{y:.2g}",12,"end")
    for i in range(6):
        x = xmin + (xmax-xmin)*i/5
        label(X(x),top+height+19,f"{x:.3g}")
    parts.append(f'<path d="M{left} {top}v{height}h{width}" fill="none" stroke="#506070"/>')
    for index,(name,values) in enumerate(series):
        color = colors[index % len(colors)]
        if kind == "line":
            coords = " ".join(f"{X(x):.2f},{Y(y):.2f}" for x,y in values)
            parts.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="2.5"/>')
        for x,y in values:
            if kind == "bar":
                bw = min(36, width/max(2,len(values))*0.65)
                base = Y(0)
                parts.append(f'<rect x="{X(x)-bw/2:.2f}" y="{min(Y(y),base):.2f}" width="{bw:.2f}" height="{abs(base-Y(y)):.2f}" fill="{color}"/>')
            else:
                parts.append(f'<circle cx="{X(x):.2f}" cy="{Y(y):.2f}" r="3.5" fill="{color}"/>')
        if len(series)>1:
            parts.append(f'<rect x="{100+index*175}" y="423" width="12" height="12" fill="{color}"/>')
            label(118+index*175,434,name,12,"start")
    label(386,405,xlabel,14)
    label(22,210,ylabel,14,extra='transform="rotate(-90 22 210)"')
    parts.append('</svg>')
    svg = "".join(parts)
    dest = Path(filename)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(svg, encoding="utf-8")
    return svg

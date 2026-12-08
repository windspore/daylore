"""Optional scene-agnostic drawing utilities. Python 3.9+, standard library only.
No built-in subjects, styles, palette, scene names, or external requests.
"""
import math
import re
import struct
import zlib
from pathlib import Path
from xml.sax.saxutils import quoteattr


def integer(*values):
    if any(type(v) is not int for v in values):
        raise ValueError('integer coordinates required')


def color(value):
    if not isinstance(value, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', value):
        raise ValueError('use an opaque #RRGGBB color')
    return tuple(bytes.fromhex(value[1:])) + (255,)


class Grid:
    def __init__(self, width, height):
        integer(width, height)
        if width <= 0 or height <= 0:
            raise ValueError('positive dimensions required')
        self.width, self.height = width, height
        self.layers = []
        self.layer('base')
        self.cells = [[((0, 0, 0, 0), False) for _ in range(width)] for _ in range(height)]

    def layer(self, name, *, texture=False):
        self.layers.append((str(name), bool(texture), []))
        return self

    def rect(self, x, y, w, h, fill):
        integer(x, y, w, h)
        rgba = color(fill)
        if w < 0 or h < 0:
            raise ValueError('negative dimensions')
        a,b,c,d = max(0,x),max(0,y),min(self.width,x+w),min(self.height,y+h)
        if a >= c or b >= d:
            return self
        _, texture, ops = self.layers[-1]
        ops.append((a,b,c-a,d-b,fill.upper()))
        for yy in range(b,d):
            self.cells[yy][a:c] = [(rgba,texture)]*(c-a)
        return self

    def polygon(self, points, fill):
        """Even-odd scan conversion at cell centers; no diagonal SVG edges."""
        points = list(points)
        if len(points) < 3:
            raise ValueError('at least 3 vertices')
        for x,y in points:
            integer(x,y)
        color(fill)
        edges = list(zip(points,points[1:]+points[:1]))
        for y in range(max(0,min(p[1] for p in points)), min(self.height,max(p[1] for p in points))):
            cy=y+.5
            cross=sorted(x1+(cy-y1)*(x2-x1)/(y2-y1) for (x1,y1),(x2,y2) in edges if min(y1,y2)<=cy<max(y1,y2))
            for left,right in zip(cross[::2],cross[1::2]):
                start,end=math.ceil(left-.5),math.ceil(right-.5)
                self.rect(start,y,end-start,1,fill)
        return self

    def matrix(self, x, y, rows, legend):
        integer(x,y)
        for dy,row in enumerate(rows):
            for dx,key in enumerate(row):
                if key != '.':
                    self.rect(x+dx,y+dy,1,1,legend[key])
        return self

    def svg(self, scale=1):
        integer(scale)
        if scale < 1: raise ValueError('positive scale required')
        parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width*scale}" height="{self.height*scale}" viewBox="0 0 {self.width} {self.height}" shape-rendering="crispEdges">']
        for i,(name,_,ops) in enumerate(self.layers):
            if not ops: continue
            parts.append(f'<g id="layer-{i}" aria-label={quoteattr(name)}>')
            parts.extend(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>' for x,y,w,h,c in ops)
            parts.append('</g>')
        return '\n'.join(parts+['</svg>',''])

    def png(self, scale=1, *, grain=0, seed=0):
        integer(scale,grain,seed)
        if scale<1 or not 0<=grain<=6: raise ValueError('scale >=1; grain 0–6')
        w,h=self.width*scale,self.height*scale
        data=bytearray()
        for y in range(h):
            data.append(0)
            for x in range(w):
                rgba,eligible=self.cells[y//scale][x//scale]
                if grain and eligible and rgba[3]:
                    n=((x*374761393)^(y*668265263)^(seed*2246822519))&0xffffffff
                    n=((n^(n>>13))*1274126177)&0xffffffff
                    d=n%(2*grain+1)-grain
                    rgba=tuple(max(0,min(255,c+d)) for c in rgba[:3])+(rgba[3],)
                data.extend(rgba)
        def chunk(t,d):
            return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
        return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',w,h,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(data,9))+chunk(b'IEND',b'')

    def export(self, stem, scale=1, *, grain=0, seed=0):
        stem=Path(stem)
        stem.with_suffix('.svg').write_text(self.svg(scale),encoding='utf-8')
        stem.with_suffix('.png').write_bytes(self.png(scale))
        if grain:
            stem.with_name(stem.name+'-textured').with_suffix('.png').write_bytes(self.png(scale,grain=grain,seed=seed))

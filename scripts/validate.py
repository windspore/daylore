"""Offline smoke tests; no third-party dependencies. --rebuild verifies study bytes."""
import argparse
import json
import re
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path
from xml.etree import ElementTree as ET
from pixelgrid import Grid

ROOT=Path(__file__).resolve().parents[1]

def decode(data):
    assert data[:8]==b'\x89PNG\r\n\x1a\n'
    i=8; blocks=[]
    while i<len(data):
        n=struct.unpack('>I',data[i:i+4])[0];t=data[i+4:i+8];v=data[i+8:i+8+n];crc=data[i+8+n:i+12+n];i+=n+12
        assert struct.unpack('>I',crc)[0]==zlib.crc32(t+v)&0xffffffff
        if t==b'IHDR': w,h,b,c,*_=struct.unpack('>2I5B',v);assert (b,c)==(8,6)
        if t==b'IDAT':blocks.append(v)
    raw=zlib.decompress(b''.join(blocks)); stride=1+4*w
    assert len(raw)==h*stride and all(raw[y*stride]==0 for y in range(h))
    return w,h,[raw[y*stride+1:(y+1)*stride] for y in range(h)]

def check_asset(stem):
    svg=ET.parse(stem.with_suffix('.svg')).getroot(); w,h=map(int,svg.attrib['viewBox'].split()[2:]);W,H,rows=decode(stem.with_suffix('.png').read_bytes());s=W//w
    assert W==w*s and H==h*s and s>0
    assert (int(svg.attrib['width']),int(svg.attrib['height']))==(W,H)
    # Replay editable rects independently; compare exact output pixels, not just palette membership.
    logical=[[b'\0'*4]*w for _ in range(h)]
    for el in svg.iter():
        tag=el.tag.split('}')[-1];assert tag in ('svg','g','rect')
        if tag=='rect':
            x,y,a,b=map(lambda k:int(el.attrib[k]),('x','y','width','height'));assert 0<=x<x+a<=w and 0<=y<y+b<=h
            rgba=bytes.fromhex(el.attrib['fill'][1:])+b'\xff'
            for yy in range(y,y+b):logical[yy][x:x+a]=[rgba]*a
    for y,row in enumerate(rows):assert row==b''.join(px*s for px in logical[y//s])
    tex=stem.with_name(stem.name+'-textured').with_suffix('.png');tw,th,tr=decode(tex.read_bytes());assert (tw,th)==(W,H)
    assert any(a!=b for a,b in zip(rows,tr))
    for a,b in zip(rows,tr):
        assert a[3::4]==b[3::4] and max(abs(x-y) for x,y in zip(a,b))<=3
    print(f'PASS {stem.name}: SVG/PNG exact grid parity, {W}x{H}, texture bounded')

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--rebuild',action='store_true');args=parser.parse_args()
    skill=(ROOT/'SKILL.md').read_text();front=skill.split('---',2)[1];name=re.search(r'^name: (.+)$',front,re.M).group(1);description=re.search(r'^description: (.+)$',front,re.M).group(1)
    assert name==ROOT.name and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) and len(name)<=64 and 0<len(description)<=1024 and len(skill.splitlines())<500
    for p in ROOT.rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' not in target and not target.startswith('#'):assert (p.parent/target.split('#')[0]).exists(),(p,target)
    d=json.loads((ROOT/'assets/palette.json').read_text());css=(ROOT/'assets/tokens.css').read_text();assert 'scenePalettes' not in d
    assert all(f'--pw-{k}: {v};' in css for k,v in d['colors'].items())
    cases=json.loads((ROOT/'evals/cases.json').read_text())['cases'];assert len(set(c['id'] for c in cases))==len(cases) and all(c['status']=='not-run' for c in cases)
    assert not (ROOT/'scripts/render.py').exists()
    print(f'PASS package: frontmatter shape, local links, token parity, {len(cases)} unique pending eval cases, no scene renderer')
    g=Grid(13,9);g.layer('arbitrary background',texture=True).rect(0,0,13,9,'#123ABC');g.layer('clean').polygon([(1,1),(8,2),(4,7)],'#FF9012');g.matrix(9,0,['XX','.X'],{'X':'#012345'})
    assert g.png(3)==g.png(3) and g.png(3,grain=3,seed=5)==g.png(3,grain=3,seed=5)
    w,h,plain=decode(g.png(3));_,_,grain=decode(g.png(3,grain=3,seed=5));assert (w,h)==(39,27)
    for y in range(h):
        for x in range(w):
            a=plain[y][4*x:4*x+4];b=grain[y][4*x:4*x+4]
            if a!=bytes.fromhex('123ABCFF'):assert a==b
    assert any(a!=b for a,b in zip(plain,grain))
    transparent=Grid(5,7);transparent.rect(1,1,2,3,'#CCBBEE');assert decode(transparent.png())[2][0]==b'\0'*20
    try:g.rect(0.5,0,1,1,'#FFFFFF');raise AssertionError('accepted fractional coordinate')
    except ValueError:pass
    print('PASS utility: arbitrary grid/color, custom polygon/matrix, determinism, masked grain, alpha, fractional-coordinate rejection')
    for stem in sorted((ROOT/'assets/examples').glob('*.py')):
        stem=stem.with_suffix('');check_asset(stem)
        if args.rebuild:
            names=[stem.with_suffix('.svg'),stem.with_suffix('.png'),stem.with_name(stem.name+'-textured').with_suffix('.png')]
            before=[p.read_bytes() for p in names];subprocess.run([sys.executable,str(stem.with_suffix('.py'))],check=True);assert before==[p.read_bytes() for p in names]
            print(f'PASS {stem.name}: repeat export byte identical')
    print('All offline checks passed. No live agent or independent visual score claimed.')

if __name__=='__main__':main()

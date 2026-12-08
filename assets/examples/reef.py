"""An underwater scene with no horizon, no standard landscape palette."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
from pixelgrid import Grid

g=Grid(144,112);r=g.rect;p=g.polygon
water='#52D6D9'; light='#9CEBE4'; deep='#44C1D1'; far='#80D9CF'; cream='#FFF2CF'; peach='#F8B6AD'; coral='#EE8EA8'; green='#38BDA0'
g.layer('open water',texture=True);r(0,0,144,112,water)
p([(0,0),(144,0),(144,20),(128,20),(128,17),(111,17),(111,12),(96,12),(96,18),(76,18),(76,22),(59,22),(59,17),(38,17),(38,11),(21,11),(21,15),(0,15)],light)
p([(0,81),(24,85),(46,93),(69,98),(92,92),(120,78),(144,75),(144,112),(0,112)],deep)
# irregular peripheral silhouettes; open central water is the focus
p([(0,56),(12,56),(12,61),(21,61),(21,70),(31,70),(31,79),(41,79),(41,93),(0,104)],far)
p([(144,42),(135,42),(135,48),(129,48),(129,60),(118,60),(118,71),(107,71),(107,91),(144,100)],far)
g.layer('seabed and rock',texture=True)
p([(0,93),(17,88),(30,91),(44,99),(68,103),(87,101),(109,91),(124,88),(144,91),(144,112),(0,112)],cream)
p([(0,83),(10,79),(18,81),(27,91),(36,94),(36,103),(0,103)],'#B6B4E9')
p([(144,73),(132,73),(126,81),(116,81),(109,92),(99,95),(99,105),(144,105)],'#A7B7E7')
r(0,103,28,3,'#F2DDB5');r(116,105,28,3,'#F2DDB5')
g.layer('hand-shaped coral and sea plants')
# branching connected clusters with unequal arm lengths
p([(12,99),(12,84),(8,84),(8,70),(12,70),(12,81),(16,81),(16,62),(21,62),(21,77),(25,77),(25,70),(30,70),(30,85),(22,85),(22,99)],coral)
r(16,66,2,12,peach);r(26,73,2,8,peach)
p([(119,96),(119,78),(113,78),(113,66),(117,66),(117,74),(122,74),(122,58),(127,58),(127,80),(133,80),(133,69),(138,69),(138,87),(128,87),(128,96)],'#E7A1CE')
r(123,61,2,13,'#F7CEE4')
p([(34,106),(34,98),(29,98),(29,91),(33,91),(33,97),(38,97),(38,86),(42,86),(42,101),(46,101),(46,94),(49,94),(49,106)],green)
p([(91,107),(91,99),(86,99),(86,91),(90,91),(90,97),(95,97),(95,88),(99,88),(99,107)],green)
# asymmetrical fish group, all individually constructed
for x,y,s,c in [(52,43,2,cream),(76,36,1,'#FFF3D4'),(83,52,1,'#F7C6AC')]:
    for dx,dy,w,h in [(2,1,6,3),(0,2,9,1),(3,0,4,5),(9,1,2,3)]:r(x+dx*s,y+dy*s,w*s,h*s,c)
    r(x+2*s,y+2*s,s,s,'#448F9D')
# very sparse glints and sand marks
for x,y,w in [(34,24,8),(101,30,5),(57,71,4),(86,17,6),(50,91,3),(72,83,5)]:r(x,y,w,1,'#ABEFE6')
for x,y in [(55,107),(64,109),(79,105),(105,110)]:r(x,y,3,1,'#EACFAE')
g.export(Path(__file__).with_suffix(''),6,grain=2,seed=19)

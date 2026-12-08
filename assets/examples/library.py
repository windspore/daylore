"""Portrait surreal library: an original vertical silhouette, not a landscape."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
from pixelgrid import Grid

g=Grid(104,148);r=g.rect;p=g.polygon
sky='#B3C8F7'; lilac='#DAD5FA'; ivory='#FFF1D0'; pink='#F3C8D6'; deep='#798BC8'; mint='#7BDCA8'; green='#4AC891'; sand='#E6BAA0'
g.layer('quiet lavender atmosphere',texture=True);r(0,0,104,148,sky)
p([(0,98),(18,98),(18,94),(33,94),(33,100),(51,100),(51,96),(70,96),(70,91),(88,91),(88,94),(104,94),(104,148),(0,148)],lilac)
p([(0,121),(13,121),(13,118),(25,118),(25,122),(44,122),(44,127),(63,127),(63,121),(82,121),(82,116),(104,116),(104,148),(0,148)],'#E9E1FA')
# cropped clouds at edges, leaving central sky clear
p([(0,29),(9,29),(9,25),(18,25),(18,29),(25,29),(25,34),(0,34)],ivory);r(0,34,17,2,pink)
p([(87,113),(94,113),(94,110),(104,110),(104,119),(87,119)],ivory);r(92,119,12,2,pink)
g.layer('floating land',texture=True)
p([(19,91),(85,91),(85,99),(78,99),(78,108),(67,108),(67,116),(56,116),(56,123),(48,123),(48,117),(38,117),(38,109),(28,109),(28,101),(19,101)],'#C1AFE8')
p([(19,91),(28,87),(44,85),(65,85),(80,89),(85,92),(85,97),(74,97),(74,100),(36,100),(36,98),(19,98)],mint)
p([(36,100),(74,100),(69,104),(60,104),(60,111),(49,111),(49,108),(39,108)],'#E5D1F2')
# bespoke book-shaped roof / open book cue
# side wall / windows / steps, vertical tower to one side
g.layer('library architecture')
r(33,57,39,34,ivory);r(64,59,8,32,'#E7CFB2');r(39,71,10,13,'#A4C8E1');r(42,73,2,10,'#DDEBF1');r(54,72,8,19,deep);r(55,73,5,17,'#A7B8E6');r(60,81,1,2,ivory)
p([(28,58),(28,53),(32,53),(32,45),(44,45),(44,48),(52,48),(52,51),(59,48),(69,48),(69,45),(77,45),(77,53),(81,53),(81,58)],'#8FA2E3')
p([(32,46),(43,46),(43,49),(51,49),(51,53),(35,53),(35,51),(32,51)],ivory)
p([(55,53),(55,50),(63,50),(63,47),(75,47),(75,52),(69,52),(69,54)],ivory)
r(52,53,2,5,'#637FBC')
r(47,91,20,2,'#D4BDDD');r(44,93,26,2,'#E9D8E8')
# small adjacent tree with stepped crown; original foliage mass
p([(20,87),(20,72),(24,72),(24,68),(31,68),(31,72),(34,72),(34,82),(30,82),(30,86),(26,86),(26,90),(23,90),(23,87)],green);r(25,86,2,6,sand)
# upper ornament is an actual small bird silhouette, not confetti
g.layer('scale accents');r(64,31,3,1,ivory);r(67,32,2,1,ivory);r(69,31,3,1,ivory)
for x,y in [(27,93),(76,93),(79,94),(38,97)]:r(x,y,2,1,'#FFF2D2')
g.export(Path(__file__).with_suffix(''),6,grain=3,seed=23)

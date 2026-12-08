"""One original composition, not a scene preset. Edit every coordinate freely."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'scripts'))
from pixelgrid import Grid

# Wide landscape, right-weighted station, left opening. No borrowed asset.
g=Grid(208,104); r=g.rect; p=g.polygon
sky='#27C8F5'; haze='#A5E3F5'; lilac='#D1CFF1'; green='#65D86E'; meadow='#D9F46D'; cream='#FFF1CD'; shadow='#E9C8B0'; teal='#3B8F96'; rail='#B4A5D4'
g.layer('daylight',texture=True);r(0,0,208,104,sky)
p([(0,48),(28,45),(47,37),(64,35),(79,42),(99,40),(120,48),(154,39),(177,32),(208,39),(208,104),(0,104)],haze)
p([(0,58),(19,56),(35,50),(55,51),(77,56),(96,52),(122,54),(145,47),(162,48),(188,54),(208,51),(208,104),(0,104)],lilac)
# asymmetrical cloud, deliberately large flat underside
p([(15,20),(22,20),(22,17),(31,17),(31,13),(42,13),(42,16),(48,16),(48,20),(54,20),(54,24),(15,24)],cream)
r(21,24,25,2,'#F5D9DF');r(29,26,12,1,'#F5D9DF')
g.layer('field and railway',texture=True)
p([(0,66),(25,63),(53,66),(74,61),(109,63),(143,59),(168,61),(208,56),(208,104),(0,104)],green)
p([(0,76),(45,74),(73,76),(105,71),(208,71),(208,104),(0,104)],meadow)
r(0,83,208,6,'#F3E2AF');r(0,86,208,2,rail);r(0,92,208,3,rail);r(0,89,208,3,'#E2D2B9')
for x in [3,16,32,49,67,86,103,121,143,164,185,202]:r(x,88,2,6,'#C4B3B8')
# off-center canopy, cropped carriage, rail cues, platform
r(102,76,106,5,'#F7D8AD');r(100,80,108,2,'#D1AF9E')
g.layer('station and carriage')
r(123,51,55,25,cream);r(166,51,12,25,shadow)
p([(112,51),(112,48),(121,48),(121,43),(134,43),(134,40),(161,40),(161,43),(176,43),(176,48),(187,48),(187,52),(112,52)],teal)
r(116,52,68,2,'#A5E3DF');r(129,58,13,10,'#8CCDDC');r(146,58,11,10,'#8CCDDC');r(161,59,9,17,'#6BACB2');r(132,60,3,7,'#D2EFF0');r(103,53,3,23,teal);r(106,53,10,2,teal)
p([(173,65),(177,61),(208,61),(208,79),(170,79),(170,68)],'#F9DC9D');r(177,64,31,7,'#79BFCB');r(179,65,9,5,'#C4EDF0');r(191,65,10,5,'#C4EDF0');r(170,74,38,2,'#F3A9A6');r(178,79,7,3,'#5F879F');r(200,79,6,3,'#5F879F')
g.layer('small foreground accents',texture=True)
for x,y in [(9,99),(18,96),(21,100),(46,101),(58,97),(79,102),(112,99),(151,101)]:
    r(x,y-1,1,3,cream);r(x-1,y,3,1,cream);r(x,y,1,1,'#F2BC62')
# foreground tree edge, not a row of procedural trees
p([(0,48),(6,48),(6,51),(10,51),(10,57),(14,57),(14,63),(9,63),(9,67),(0,67)],'#44C97A');r(3,66,2,10,'#E1C69D')
g.export(Path(__file__).with_suffix(''),5,grain=3,seed=7)

"""MAG7 full storyboard sheet in edit order. Run from the episode folder:
python3 07_QA/build_full_storyboard.py <output.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont
B = '02_STORYBOARD/'; T = '06_EDIT/title_cards/'
fr = [('S01 aerial', B+'ACT_01/MAG7_SHOT_01_START_R02.png'), ('S02 BBY TIGR', B+'ACT_01/MAG7_SHOT_02_START_R02.png'),
      ('S03 stop A', B+'ACT_01/MAG7_SHOT_03_START_R03.png'), ('S03 stop B', B+'ACT_01/MAG7_SHOT_03_END_R03.png'),
      ('S04 exit A', B+'ACT_01/MAG7_SHOT_04_START_R06.png'), ('S04 exit B', B+'ACT_01/MAG7_SHOT_04_END_R04.png'),
      ('S05 revs: turn A', B+'ACT_01/MAG7_SHOT_05_START_R03.png'), ('S05 turn B', B+'ACT_01/MAG7_SHOT_05_END_R02.png'),
      ('S06 empty', '01_REFERENCES/CAMERA_MASTERS/CAM_WHEEL_EMPTY_R02.png')]
names = ['Linda', 'Walter', 'Penny', 'Stan', 'Sonny', 'Eva', 'Rachel']
for i, n in enumerate(names): fr.append((f'S{6+i:02d} {n} wheel', B+f'ACT_02/MAG7_SHOT_{6+i:02d}_END_R01.png'))
hero = {13: 'LINDA_HERO_R02', 14: 'WALTER_HERO_R02', 15: 'PENNY_HERO_R02', 16: 'STAN_HERO_R04', 17: 'SONNY_HERO_R03', 18: 'EVA_HERO_R06', 19: 'RACHEL_HERO_R02'}
ends = {13: 'R02', 18: 'R02'}
for i, n in enumerate(names):
    s = 13 + i
    fr += [(f'S{s} {n} foot A', B+f'ACT_03/MAG7_SHOT_{s}_START_R01.png'), (f'S{s} {n} foot B', B+f'ACT_03/MAG7_SHOT_{s}_END_{ends.get(s, "R01")}.png'),
           (f'S{s}H {n} hero', B+f'ACT_03/MAG7_SHOT_{s}H_{hero[s]}.png')]
fr += [('0:40 S21 pan A', B+'ACT_04/MAG7_SHOT_21_PAN_START_R01.png'), ('S21 pan B', B+'ACT_04/MAG7_SHOT_21_PAN_END_R01.png'),
       ('0:43 S22 lineup', B+'ACT_04/MAG7_SHOT_22_START_R09.png'), ('0:45 S21P title', B+'ACT_04/MAG7_SHOT_21P_TITLE_R01.png'),
       ('0:47 S23 turn', B+'ACT_04/MAG7_SHOT_23_START_R05.png'), ('S23A nose', B+'ACT_04/MAG7_SHOT_23A_R01.png'),
       ('S23B rear', B+'ACT_04/MAG7_SHOT_23B_R02.png'), ('S23C stop', B+'ACT_04/MAG7_SHOT_23C_R06.png'),
       ('0:51.5 S26 Noelle', B+'ACT_05/MAG7_SHOT_26_START_R02.png'), ('S26 glasses', B+'ACT_05/MAG7_SHOT_26_END_R07.png'),
       ('0:52.5 S24 pump A', B+'ACT_05/MAG7_SHOT_24_START_R03.png'), ('S24 pump B', B+'ACT_05/MAG7_SHOT_24_END_R03.png'),
       ('0:53.5 S25 Allison', B+'ACT_05/MAG7_SHOT_25_START_R05.png'), ('0:56 S27 pan A', B+'ACT_05/MAG7_SHOT_27_PAN_START_R02.png'),
       ('S27 pan B', B+'ACT_05/MAG7_SHOT_27_PAN_END_R02.png'), ('0:59 S28 lineup+A', B+'ACT_05/MAG7_SHOT_28_START_R01.png'),
       ('1:01 S29 highlight', T+'MAG7_S29_TITLE_HIGHLIGHT_R01.png'), ('S29 EIGHT', T+'MAG7_S29_TITLE_REDLINE_EIGHT_R01.png')]
W, H, C = 240, 428, 10; R = -(-len(fr) // C)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
sh = Image.new('RGB', (8 + C * (W + 8), 8 + R * (H + 30)), 'white'); d = ImageDraw.Draw(sh)
for k, (lab, p) in enumerate(fr):
    im = Image.open(p).convert('RGB'); im.thumbnail((W, H))
    x = 8 + (k % C) * (W + 8); y = 8 + (k // C) * (H + 30)
    sh.paste(im, (x + (W - im.width) // 2, y + 24 + (H - 6 - im.height) // 2)); d.text((x, y + 2), lab, fill='black', font=f)
sh.save(sys.argv[1], quality=85); print(len(fr), sh.size)

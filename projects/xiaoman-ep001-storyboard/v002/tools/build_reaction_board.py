from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont,ImageOps
BASE=Path(__file__).resolve().parents[1]; OUT=BASE/'output'; OUT.mkdir(exist_ok=True)
src=BASE/'generated/mother-reaction-6-v001.png'
if not src.exists(): raise SystemExit('No returned image; do not create placeholder storyboard.')
sheet=Image.open(src).convert('RGB')
items=[('SH090 / 空间建立','母左、女右、收布人后右；桌上布与手持布是两件。','先交代关系；回忆服装、布纹仍为候选。'),('SH100A / 质问','小满双手托住未裁整匹布，不服但尚未后悔。','小满：这还没动过呢，怎么跟边角一个价？'),('SH110A / 手停','接SH105伤话句尾，母亲指腹仍贴同一折角。','前一镜台词：这价也卖，您做多少年都一样。'),('SH110B / 母亲反应','眼神垂下，嘴闭住，受伤而克制。','无新增台词；不继承人物母版的笑容。'),('SH115 / 欲言','小满仍托同一匹布，嘴唇动却没收回话。','无道歉台词；布匹与持握须核对。'),('SH115 / 结束姿势','双人距离与停顿，接母亲电话声回北京。','本格是同镜结束姿势，不额外增加镜号。')]
board=Image.new('RGB',(2200,2260),'#f3f0e9'); d=ImageDraw.Draw(board)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',n)
def txt(x,y,s,n=25,width=1010):
    line=''
    for ch in s:
        if font(n).getlength(line+ch)>width: d.text((x,y),line,font=font(n),fill='#273541'); y+=n+10; line=''
        line+=ch
    d.text((x,y),line,font=font(n),fill='#273541')
txt(45,20,'《橱窗里的我》v002 / 母亲反应段 / 六个关键姿势候选',38,2100)
txt(45,80,'对照任务：空间 → 质问 → 伤话后的手停 → 母亲脸 → 小满欲言 → 停顿；非完整动画。',25,2100)
for i,(title,action,audio) in enumerate(items):
    col,row=i%2,i//2; x=45+col*1080; y=145+row*695
    box=(round(col*sheet.width/2)+4,round(row*sheet.height/3)+4,round((col+1)*sheet.width/2)-4,round((row+1)*sheet.height/3)-4)
    crop=ImageOps.fit(sheet.crop(box),(1030,579)); board.paste(crop,(x,y))
    txt(x,y+585,title,26); txt(x,y+625,action,22); txt(x,y+657,audio,20)
board.save(OUT/'mother-reaction-board-v002.png')
(BASE/'source/mother-frame-map-v001.json').write_text(json.dumps({'image':str(src),'panel_map':[{'panel':i+1,'label':it[0]} for i,it in enumerate(items)],'claim':'new generated key-pose candidates; no visual or movement approval implied'},ensure_ascii=False,indent=2),encoding='utf-8')
print(OUT/'mother-reaction-board-v002.png')

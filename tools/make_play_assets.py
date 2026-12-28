import pathlib,sys
from PIL import Image,ImageDraw
src=pathlib.Path(sys.argv[1]); out=pathlib.Path("play-store"); out.mkdir(exist_ok=True)
im=Image.open(src).convert("RGBA")
icon=im.resize((512,512),Image.LANCZOS); icon.save(out/"icon-512.png")
bg=Image.new("RGB",(1024,500),(243,237,247))
d=ImageDraw.Draw(bg)
for y in range(500): d.line([(0,y),(1024,y)],fill=(243-y//8,237-y//10,247-y//12))
art=im.resize((420,420),Image.LANCZOS); bg.paste(art,(302,40),art)
bg.save(out/"feature-graphic-1024x500.png")
print(icon.size,bg.size)

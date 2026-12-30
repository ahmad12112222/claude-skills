import sys;from PIL import Image,ImageDraw
F=sys.argv[3:];n=int(sys.argv[2]);w=1920//n;h=w*9//16;c=Image.new('RGB',(1920,h*((len(F)+n-1)//n)))
for i,f in enumerate(F):
    try:m=Image.open(f).convert('RGB').resize((w,h));ImageDraw.Draw(m).text((6,4),f.split('/')[-1][:-4],fill='white',stroke_width=2,stroke_fill='black');c.paste(m,(i%n*w,i//n*h))
    except Exception as e:print(f,e)
c.save(sys.argv[1])

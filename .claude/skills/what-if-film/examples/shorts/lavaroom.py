"""The living room, once the floor has gone.   lavaroom.py DIR cam.."""
src=open('room4.py').read() if __import__('os').path.exists('room4.py') else open('room3.py').read();i=src.index("bw=mat('BCE6FC'");src=src[:i].replace("plant((-2.62,-1.75,0),1.25,'3E7FB8',9)",'');RS=open('room.py').read().replace("wl=mat('F4DDB2'","wl=mat('8CC4E0'");RS=RS.replace('emit=.45','emit=.02').replace("mat('BFE4F4'","mat('5A86A8'");_o=open
def open(f,*a):
    import io
    return io.StringIO(RS) if f=='room.py' else _o(f,*a)
exec(src);from paint import *
[setattr(q,'hide_render',True) or setattr(q,'hide_viewport',True) for q in PARTY]
# lava light from underneath
lv=mat('FF6A10',.6,.3,.0,3,emit=1.15);box((-.4,-1,.055),(4.6,4.2,.02),lv,0)
box((-.4,-5.2,2.),(4.6,.05,2.),wl,0);box((-.4,-1,4.0),(4.6,4.2,.03),mat('FBF2DE',.8),0)
# more to climb on: an armchair, a bookcase, a tall lamp, a dining table and a globe
rb((2.75,-.55,.42),(.46,.46,.22),.12,mat('E8553C',.9,.05,.2,40));rb((3.15,-.55,.80),(.14,.48,.46),.12,mat('E8553C',.9,.05,.2,40));[rb((2.78,-.55+q*.47,.62),(.42,.11,.16),.09,mat('D8452E',.9,.05,.2,40)) for q in(-1,1)];rb((2.66,-.55,.68),(.36,.36,.09),.08,mat('F6C445',.9,.05,.2,40))
bk=mat('A8683C',.4,.2,.12,7,'woodz',coat=.3);[box((-4.05,y,1.25),(.20,.025,1.25),bk,.008) for y in(-1.45,-.05)];[box((-4.05,-.75,z),(.20,.70,.022),bk,.006) for z in(.12,.62,1.12,1.62,2.12,2.5)];b=Batch(5);rr=np.random.default_rng(6)
for z in(.64,1.14,1.64):
    y=-1.38
    while y<-.2:
        h=rr.uniform(.14,.21);w_=rr.uniform(.022,.042);b.box((-4.02,y,z+h),(.13,w_,h),('D8453A','3E7FB8','F2C14E','4A9A6A','8A5AA8','F4F1EA','E8885A')[int(rr.integers(7))],None,.05);y+=w_*2+.006
b.done(mat('FFFFFF',.7,.06,.1,20,attr=1),bevel=.005,seg=1)
for x,y in((-1.8,-.6),(1.6,-.4),(0,-3.2)):l=bpy.data.lights.new('a','AREA');l.energy=30;l.size=1.6;l.color=lin('FFE2B8')[:3];o=bpy.data.objects.new('a',l);o.location=(x,y,3.9);bpy.context.scene.collection.objects.link(o)
go(dict(A=((.10,-4.0,1.55),(-.10,1.6,1.15)),B=((-3.3,-2.0,.95),(1.9,1.7,1.10)),C=((.2,-2.6,3.55),(-.1,.9,.1)),D=((2.6,-2.4,1.0),(-2.0,1.6,1.05))))

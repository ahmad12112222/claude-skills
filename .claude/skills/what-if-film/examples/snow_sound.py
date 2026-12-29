S=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'punch_sound.py')).read();S=S[:S.index("add(0,4.5")].replace("4.5*sr","9*sr")
exec(S)
add(0,9,lambda x,m:bp(nz(m),90,420)*(1+.45*np.sin(x*1.7)),.13);add(0,9,lambda x,m:bp(nz(m),900,2200)*(1+np.sin(x*1.1+1))**2,.035)
add(0,5.3,lambda x,m:(np.sin(2*np.pi*55*x)+.6*np.sin(2*np.pi*58.3*x)+.35*np.sin(2*np.pi*82.4*x))*np.minimum(1,x/2.5)*np.minimum(1,(5.3-x)/.08),.16)  # low drone, cut dead before the action
for f in(56,190):add(fr(f),.9,lambda x,m:bp(nz(m),500,1700)*np.sin(np.pi*np.minimum(1,x/.9))**2,.10)
add(fr(87),.45,lambda x,m:bp(nz(m),700,3500)*(np.sin(x*140)>.2)*np.exp(-x*5),.22)      # snow creaks under the heel
for f in(95,97,99,101,103):add(fr(f),.03,lambda x,m:np.sin(2*np.pi*1900*x)*np.exp(-x*160),.09)
add(fr(110),.3,lambda x,m:np.sin(2*np.pi*(90*x))*np.exp(-x*14),.35)
for f in(129,133,142):add(fr(f),.22,lambda x,m:bp(nz(m),60,900)*np.exp(-x*22),.38)
add(fr(131),.42,lambda x,m:bp(nz(m),350,1100)*np.exp(-((x-.27)/.09)**2),.60)
add(fr(138),.16,lambda x,m:np.sin(2*np.pi*190*x)*np.exp(-x*45)+.7*bp(nz(m),900,3500)*np.exp(-x*60),.42)   # the tap: small on purpose
add(fr(153),2.4,lambda x,m:2.6*np.sin(2*np.pi*(38*x+10*(1-np.exp(-x*16))))*np.exp(-x*3.0)+bp(nz(m),60,900)*np.exp(-x*2.6),.98)
add(fr(153),2.8,lambda x,m:bp(nz(m),500,3200)*np.minimum(1,x/.15)*np.exp(-x*1.5),.26)
out=np.tanh(out*1.15)*.85;out[-8000:]*=np.linspace(1,0,8000)
w=wave.open('snow.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype('<i2').tobytes())

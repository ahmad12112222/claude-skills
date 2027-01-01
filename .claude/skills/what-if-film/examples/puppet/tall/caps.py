import json
L=json.load(open('/tmp/claude-0/s/438989015424/scratchpad/tk/caps_raw.json'))
FIX={0:"What if your dad was secretly training you to be a ninja...",1:"...and you had no idea?",2:"You're one day old, and the whole family's come to stare at you.",9:"You laugh.",14:"...Martin.",15:"...Click.",16:"How long have you been there?",17:"Since breakfast.",18:"Doing what?",19:"Being a lamp.",20:"In twenty years, nobody's ever spotted your dad.",27:"Every Saturday, Mum goes to work.",30:"Get the remote, and you pick the cartoon.",32:"No cartoon.",33:"By Christmas, you know where every single brick is.",44:"The first time,",49:"So you slow down.",58:"Then Dad buys too much bubble wrap.",59:"Why is the floor...",61:"It's warmer.",62:"No.",74:"The sock drawer's upstairs.",77:"Through the window?",81:"The third one lands on Mum.",82:"Martin!",88:"Hm.",89:"When it rains, you play hide and seek",90:"in the clothes shop.",98:"You stand in the window with your arm out.",99:"He walks past you.",100:"Four times.",101:"A lady tries to buy your jacket.",102:"And for the first time ever,",103:"Dad has to say it.",104:"All right. I give up.",111:"You're small. Have a look at that window.",118:"Sandwich?",119:"Do I want to know?",121:"By spring, you can do it before he's finished saying...",122:"Oh n--",124:"But there's just one small problem.",126:"Inku?",130:"You've been absent for a hundred and twelve days.",140:"Except Omari.",146:"The floor goes pop.",148:"Why don't you pop?",149:"The socks. That's throwing stars.",150:"The dog. That's sneaking past guards.",151:"The gap. That's breaking in.",152:"The hat was a disguise... for the dog.",154:"Your dad's a ninja.",156:"Your dad once lost a fight with a deckchair.",158:"How long have you had that lamp?",160:"Where does it plug in?",163:"...Dad?",165:"Part time.",167:"You've opened that fridge every day for ten years.",169:"Toys.",176:"and the next morning, it's back on their doorstep.",178:"We don't take things, son. We put them back.",179:"Can I have the leg?",184:"Find me before the bell rings at six.",185:"And if I don't?",186:"You blink.",187:"And he's gone.",188:"There's just a red tie on the floor.",214:"But everybody's boots go crunch.",216:"Thirty metres of fresh snow.",228:"It rings at six.",229:"It's one minute to.",230:"What? What is it?",242:"Found you.",243:"Six o'clock exactly.",244:"Why didn't you help her?",247:"It's clicked for eleven years."}
COL=dict(nar='FFFFFF',ink='6FE3FF',dad='FFB04A',mum='FF9AD8',oma='8CF07A',len='C79BFF',gra='C79BFF',pip='FFE14A',fox='C79BFF',hol='C79BFF')
def cards():   # (start, end, words, colour) in film seconds
    o=[]
    for i,(t,d,f,s) in enumerate(L):
        s=FIX.get(i,s).replace(' mom',' Mum').strip()
        if not s:print('no words',i);continue
        w=s.upper().split();G=[[]]
        for k,x in enumerate(w):
            n=len(' '.join(G[-1]+[x]))
            if G[-1] and (n>19 or len(G[-1])>=4):G.append([])
            G[-1].append(x)
            if x[-1] in '.?!,' and k<len(w)-1 and len(' '.join(G[-1]))>6:G.append([])
        if len(G)>1 and len(' '.join(G[-1]))<5 and len(' '.join(G[-2]+G[-1]))<24:_l=G.pop();G[-1]+=_l
        q=[len(' '.join(g))+2 for g in G];T=sum(q);p=t
        for g,z in zip(G,q):e=p+d*z/T;o.append([p,e,' '.join(g),COL[f[:3]]]);p=e
    o.sort();return o
if __name__=='__main__':C=cards();print(len(C));print(' / '.join(c[2] for c in C[:60]))

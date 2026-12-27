import sys,os
import secours;T=dict(secours.S)
import dehors;T.update(dehors.S)
import m1;L=[dict(m1.S)]
import m2;L.append(dict(m2.S))
import m3;L.append(dict(m3.S))
import m4;L.append(dict(m4.S))
from corps import essai
for d in L:
    for n in [n for n in d if T.get(n) is d[n]]:del d[n]
    assert not set(d)&set(T),set(d)&set(T);T.update(d)
D='/home/claude/atelier/fin/';os.makedirs(D,exist_ok=True)
a=sys.argv[1:]
q=[n for d in L for n in d if not os.path.exists(D+n+'_0.png')] if a==['neuf'] else a
essai(q,T,640,400,28,D)
print('FINI',len(q),flush=True)

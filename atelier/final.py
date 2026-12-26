import sys
import secours;A=dict(secours.S)
import dehors;B=dict(dehors.S)
from corps import essai
print(len(A),len(B));import os;os.makedirs('/home/claude/atelier/fin',exist_ok=True)
T={**A,**B};q=sys.argv[1:] or [n for n in T if n not in('bb0','mdessus','mrelief')]
essai(q,T,640,400,28,'/home/claude/atelier/fin/')

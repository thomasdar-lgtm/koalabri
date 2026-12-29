"""Essai de l'interface dans un navigateur : parcours, calculs, fusion, captures."""
import sys, pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent; U=(R/'app/src/main/assets/www/index.html').as_uri(); O=pathlib.Path('/tmp/shots'); O.mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':360,'height':780},device_scale_factor=2)
    err=[]; g.on('pageerror',lambda e:err.append(str(e))); g.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
    g.goto(U); g.wait_for_timeout(300); shot=lambda n:g.screenshot(path=str(O/f'{n}.png'))
    J=g.evaluate; J('marge(32)'); tap=lambda s:g.click(s)
    assert J("bilan().jours")==0; shot('01-vide')
    assert J("besoin(articles().find(a=>a.id==='m-eau'))")==240 and J("besoin(articles().find(a=>a.id==='s-eau'))")==24
    assert J("besoin(articles().find(a=>a.id==='m-cereal'))")==42
    J("KIT.forEach(k=>{if(k[1]==='sac')E.items[k[0]]={t:1,lots:[{q:besoin({mode:k[5],q:k[6],u:k[7]}),exp:''}]}});E.items['m-eau']={t:1,lots:[{q:120,exp:'2028-04-01'}]};E.items['m-cereal']={t:1,lots:[{q:30,exp:'2027-02-10'}]};E.items['m-legume']={t:1,lots:[{q:30,exp:'2027-01-12'}]};E.items['m-fruit']={t:1,lots:[{q:14,exp:''}]};garder();rendre()")
    assert J("bilan().jours")==15, J("bilan()")
    shot('02-abri')
    tap('nav [data-v=kit]'); shot('03-kit-sac'); tap('[data-a=zone][data-v=maison]'); shot('04-kit-maison')
    tap('.corps[data-v=m-lait]'); tap('[data-a=lotp]'); g.fill('.lot .q','12,5'); g.fill('.lot .d','2027-06-01'); shot('05-article'); tap('[data-a=itemok]'); assert J("stock('m-lait')")==12.5
    tap('.cob[data-v=m-savon]'); assert J("stock('m-savon')")==8; tap('.cob[data-v=m-savon]'); assert J("stock('m-savon')")==0
    tap('[data-a=nouveau]'); g.fill('#nn','<b>Croquettes</b>'); tap('[data-a=nouvok]'); assert '<b>Croquettes</b>' in g.inner_text('#vue')
    tap('nav [data-v=crises]'); shot('06-situations')
    J("va('crise','feu')"); tap('.etapes button'); assert J("$('.etapes .fait')!==null"); shot('06-etape'); J('retour()')
    for i in J("CRISES.map(c=>c.id)"):
        J(f"va('crise','{i}')"); assert J("$('#vue').scrollWidth<=360"),i
        if i in('blackout','guerre'): shot('07-'+i)
        J('retour()')
    tap('nav [data-v=tutos]'); shot('08-tutos')
    g.fill('#ch','brulure'); assert 'Brûlure' in g.text_content('#lt'); g.wait_for_timeout(120); assert g.locator('#lt .tuto',has_text='Brûlure').first.is_visible(); shot('08b-recherche'); g.fill('#ch','')
    for i in J("TUTOS.map(c=>c.id)"):
        J(f"va('tuto','{i}')"); assert J("$('#vue').scrollWidth<=360"),i
        if i in('ballon','soleil'): shot('09-'+i)
        if J(f"GE.cles.includes('{i}')"): assert J(f"document.querySelectorAll('li.ill').length===TUTOS.find(t=>t.id==='{i}').e.length"),i; g.screenshot(path=str(O/f'09-{i}.png')); J("$('#vue').scrollTop=430"); shot('09b-'+i)
        J('retour()')
    # images des personnages : toutes présentes, et une seule visible à la fois dans un mouvement
    n=J("(async()=>{const u=new Set;for(const k of GE.cles)for(let i=0;i<GE.nb(k);i++)for(const m of GE.svg(k,i).matchAll(/img\\/[^\"]+/g))u.add(m[0]);const l=await Promise.all([...u].map(s=>new Promise(f=>{const i=new Image;i.onload=()=>f(i.naturalWidth===1080);i.onerror=()=>f(false);i.src=s})));return l.every(x=>x)?l.length:-1})()"); assert n>80,n
    n=J("(async()=>{const l=await Promise.all(GE.cles.flatMap(k=>[...GE.cle(k,'').matchAll(/img\\/mini[^\"]+/g)]).map(m=>new Promise(f=>{const i=new Image;i.onload=()=>f(i.naturalWidth===480);i.onerror=()=>f(false);i.src=m[0]})));return l.every(x=>x)?l.length:-1})()"); assert n>8,n
    # chaque étape de chaque tuto a son image
    x=J("TUTOS.filter(t=>!GE.cles.includes(t.id)||GE.nb(t.id)!==t.e.length||t.e.some((_,i)=>!GE.svg(t.id,i)||/undefined|NaN/.test(GE.svg(t.id,i)))).map(t=>t.id)"); assert x==[],x
    J("va('tuto','rcp')")
    for _ in range(12): g.wait_for_timeout(53); assert J("[...document.querySelectorAll('li.ill')][3].querySelectorAll('image').length")==4 and J("[...[...document.querySelectorAll('li.ill')][3].querySelectorAll('image')].filter(e=>getComputedStyle(e).opacity==='1').length")==1
    J('retour()')
    tap('nav [data-v=outils]'); shot('10-outils')
    for v in('nums','plan','metro','bous','pos','minut','coupure','garrot','regl'):
        J(f"va('{v}')"); g.wait_for_timeout(60); assert J("$('#vue').scrollWidth<=360"),v; shot('11-'+v)
        if v=='metro': tap('#mb'); g.wait_for_timeout(2300); n=int(g.inner_text('#po')); assert 4<=n<=6,n; shot('11-metro-on')
        if v=='minut': tap('#mib'); g.wait_for_timeout(1500); assert g.inner_text('#mi') in('4:58','4:59')
        if v=='coupure': tap('[data-a=coupdeb]'); J("E.coupure=Date.now()-5.5*36e5;rendre()"); shot('11-coupure-on')
        if v=='plan': g.fill('[data-c=rdv1]','Place de la mairie'); assert J("E.plan.rdv1.v")=='Place de la mairie'
        J('retour()')
    assert J("fusion({items:{'m-sel':{t:5,lots:[{q:1}]}}},{items:{'m-sel':{t:9,lots:[{q:3}]},'__proto__x':{}},plan:{rdv1:{v:'A',t:2}}}).items['m-sel'].lots[0].q")==3
    J("recu('{\"appli\":\"autre\"}')"); J("recu(JSON.stringify({appli:'koalabri',etat:{items:{'m-sel':{t:9e15,lots:[{q:2,exp:'zz'}]}}}}))"); assert J("stock('m-sel')")==2 and J("E.plan.rdv1.v")=='Place de la mairie'
    g.reload(); assert J("stock('m-lait')")==12.5
    J("pile=[['abri']];rendre()"); assert J("retour()") is False
    g.set_viewport_size({'width':320,'height':640})
    for v in('abri','kit','crises','tutos','outils','regl','metro'):
        J(f"pile=[['abri'],['{v}']];rendre()"); assert J("$('#vue').scrollWidth<=320"),('320',v)
    # lecture à voix haute, avec un faux téléphone
    g=b.new_page(viewport={'width':360,'height':780},device_scale_factor=2); g.on('pageerror',lambda e:err.append(str(e))); J=g.evaluate; tap=lambda s:g.click(s)
    g.add_init_script("window.dits=[];window.tus=0;window.eveils=[];window.Pont=new Proxy({dire:(t,i)=>{dits.push([t,i]);voixDebut(i)},taire:()=>{tus++},muet:()=>false,eveil:b=>eveils.push(b),lire:()=>'',version:()=>'x',marge:()=>32},{get:(o,k)=>o[k]||(()=>'')})")
    g.goto(U); g.wait_for_timeout(300); J("va('tuto','rcp')"); N=J("TUTOS.find(t=>t.id==='rcp').e.length"); fin=lambda:J("voixFinie(dits.at(-1)[1])")
    shot('12-ecoute'); tap('.ecoute'); assert J("dits.length")==1 and J("eveils.at(-1)") is True
    fin(); g.wait_for_timeout(1700); assert J("dits.at(-1)[0]").startswith('Étape 1.'); g.wait_for_timeout(500); shot('12-lecture')
    tap('#lect [data-v="1"]'); tap('#lect [data-v="1"]'); assert J("dits.at(-1)[0]").startswith('Étape 3.'); g.wait_for_timeout(900)
    assert J("(()=>{const r=$('.lu').getBoundingClientRect(),v=$('#vue').getBoundingClientRect();return r.top>=v.top-1&&r.bottom<=v.bottom+1})()"),'étape lue hors de l’écran'
    J("voixFinie(dits[0][1])"); g.wait_for_timeout(1700); assert J("dits.at(-1)[0]").startswith('Étape 3.')  # une vieille fin ne fait pas avancer
    tap('.jeu'); assert J("lec.joue") is False; fin(); g.wait_for_timeout(1700); assert J("dits.length")==4
    tap('.jeu'); assert J("dits.length")==5 and J("dits.at(-1)[0]").startswith('Étape 3.')
    J("A.appris('rcp')"); assert J("lec&&lec.joue") and J("$$=document.querySelectorAll('.lu').length")==1
    J("lec.i=lec.l.length-2;A.lecv(1)"); fin(); g.wait_for_timeout(1700); assert J("lec") is None and J("eveils.at(-1)") is False and J("getComputedStyle($('#lect')).display")=='none'
    tap('.ecoute'); J("retour()"); assert J("lec") is None
    J("va('tuto','poison')"); tap('.ecoute'); J("voixPause()"); assert J("lec.joue") is False; J("A.lecp()"); J("voixErreur(lec.dit,'absente')"); assert 'voix française' in g.text_content('#voile'); shot('12-absente'); J("ferme();retour()")
    J("va('crise','feu')"); tap('.ecoute'); J("A.lecv(1)"); g.wait_for_timeout(700); shot('12-situation'); J("retour()"); assert J("lec") is None
    x=J("[...TUTOS.map(t=>['tuto',t.id]),...CRISES.map(c=>['crise',c.id])].flatMap(([e,i])=>{va(e,i);const l=morceaux(e,i),r=l.filter(m=>!m.e()||!oral(m.t)||/undefined|[<>«»()]|\\d (cm|cl|kg|g|m|L|min)(?![a-zà-ÿ])/.test(oral(m.t))).map(m=>i+' : '+oral(m.t));retour();return r})"); assert x==[],x
    assert not err,err; print('OK, aucune erreur'); b.close()

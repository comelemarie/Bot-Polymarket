"""Assemble les planches de validation. usage: planches.py dossier_yeux"""
import sys; from PIL import Image, ImageDraw, ImageFont
R='../references/'; F=lambda s,b='-Bold':ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf',s)
def sheet(out,items,cols,w,h):
    n=len(items); rows=-(-n//cols); g=12; lab=40; S=Image.new('RGB',(cols*(w+g)+g,rows*(h+lab+g)+g),'#101116'); d=ImageDraw.Draw(S)
    for i,(p,t) in enumerate(items):
        x=g+i%cols*(w+g); y=g+i//cols*(h+lab+g); S.paste(Image.open(p).resize((w,h),Image.LANCZOS),(x,y)); d.text((x+6,y+h+8),t,font=F(20),fill='#eadfd0')
    S.save(R+out,quality=92)
E=['endormi','fier','heureux','inquiet','incrédule','triste','amer','en colère','désespéré','éteint','déterminé','amoureux','apaisé']
sheet('planche_2_yeux.jpg',[(f'{sys.argv[1]}/oeil_E{i+1}.png',f'E{i+1}  {t}') for i,t in enumerate(E)],5,380,285)
I=lambda *a:[(R+k+'.png',t) for k,t in a]
sheet('planche_1_personnages.jpg',I(('perso','Personnage : face, 3/4, profil, dos'),('adam','Adam : capuche, montre au poignet droit'),('amis','Les quatre amis'),('appareils',"Six appareils de la foule")),2,960,540)
sheet('planche_3_decors.jpg',I(('salon_chaud','Salon chaud'),('salon_blafard','Salon blafard'),('salon_aube','Salon aube'),('rue_pluie','Rue pluie (cadre B)'),('rue_orage','Rue orage (cadre B)'),('rue_apres','Rue après la pluie (cadre B)')),2,960,540)
sheet('planche_4_cadres.jpg',I(('cadre_A','Cadre A : le salon'),('rue_pluie','Cadre B : la pluie'),('cadre_C','Cadre C : la souris'),('cadre_D',"Cadre D : l'œil")),2,960,540)

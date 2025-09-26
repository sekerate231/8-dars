# Birinchi vazifa
son=int(input('soni kiriting'))
if son>=0:
    print('musbat')
elif son<=0:
    print('mafiy son')
# Ikkinchi vazifa
yosh=int(input('yoshingizni kiriting'))
if yosh>=18:
    print("hush kelibsiz")
elif yosh<=18:
    print('Yoshingiz yetarli emas')
# Uchunchi vazifa
son1=int(input('soni kiriting'))
son2=int(input('soni kiriting'))
if son1>son2:
    print(f"eng katta son {son1}")
elif son2>son1:
    print(f'eng katta son {son2} ')
# Beshinchi vazifa
login=(input('login kiriting: '))
parol=(input('parolinginzni kiriting: '))
if login=='ema23' and parol=='okak23':
    print('xushi kelibzis')
elif login!='ema23' and parol!='okak23':
    print('Login yoki parol notogri')

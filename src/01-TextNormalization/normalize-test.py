from turkish_normalization import build_turkish_normalizer

# test 

text = """
Benim e-posta adresimaslank@csystem.org. Ama Ali Hocanınki ali@csystem.org. 
Gürbüz Hocanun ise gurbuzaslan@superonline.com. 4 byte ile yazılabilecek en 
büyük işaretsiz tam sayı: Dört milyar iki yüz doksan dört milyon dokuz yüz altmış yedi bin iki yüz doksan beş.  🌍 Merhaba dünya! 👋 Bugün harika bir gün ☀️ ve ben çok mutluyum 😄. Sabah kahvemi. Çibörek lezzetli bir hamurişidir #yemek, @ali.
Selam nbr? Saol iyilik. Bişi sorcam. Ahmet geliyo mu? Aklına birşey geliyor mu?
Mrb nasılsın? İvedilikle gelebilir misin? İdrak etmek bu kadar zor mu? Bu kadar çoook mu?
-----------------------------
"""

tpl = build_turkish_normalizer()
normalized_text = tpl(text)
print(normalized_text)
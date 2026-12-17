# Kâtip Klavye: tek dosyalı kaynaktan çok sayfalı site üretir.  Kullanım: python3 build.py [SITE_URL]
import re,json,os,sys,shutil,html,datetime
_D=os.path.dirname(os.path.abspath(__file__)); KAYNAK=os.path.join(_D,'KatipKlavye.html'); CIKTI=os.path.join(_D,'..','site')
SITE_URL=(sys.argv[1].rstrip('/') if len(sys.argv)>1 else '')   # alan adı belli olunca verilecek
SIRKET='Bosphorus Global İnşaat Turizm ve Dış Ticaret Limited Şirketi'; EPOSTA='iletisim@katipklavyesi.com'; ADRES='Halil Rıfat Paşa Mah. Yüzer Havuz Sk. Perpa Ticaret Merkezi B Blok No: 1/1 İç Kapı No: 2484 Şişli / İstanbul<br>İstanbul Ticaret Sicili No: 341373-5 · MERSİS No: 0180094375400001 · Şişli Vergi Dairesi'
TEMAS="<script>(function(){var k=true;try{var t=JSON.parse(localStorage.getItem('katipKlavye_v1')||'{}');k=!(t.temaV&&t.tema==='acik');}catch(e){}if(k)document.body.classList.add('koyu');})();</script>"
TEMAY="<script>(function(){var A='katipKlavye_v1',b=document.getElementById('temaDugme');function yaz(){if(b)b.textContent=document.body.classList.contains('koyu')?'\\u2600 Aydınlık mod':'\\u263e Karanlık mod';}yaz();if(b)b.addEventListener('click',function(){var k=!document.body.classList.contains('koyu');document.body.classList.toggle('koyu',k);try{var t=JSON.parse(localStorage.getItem(A)||'{}');t.tema=k?'koyu':'acik';t.temaV=1;localStorage.setItem(A,JSON.stringify(t));}catch(e){}yaz();});})();</script>"
ILET=EPOSTA if EPOSTA else 'yukarıdaki adrese yazılı olarak başvurabilirsiniz.'
EK=(' · '+EPOSTA) if EPOSTA else ''
h=open(KAYNAK,encoding='utf-8').read()
css=re.search(r'<style>(.*?)</style>',h,re.S).group(1)
scripts=re.findall(r'<script>(.*?)</script>',h,re.S); assert len(scripts)==2
veri_js,app_js=scripts
m=re.search(r"var SALONSES='([A-Za-z0-9+/=]+)';\n",app_js); ses_js="window.SALONSES='"+m.group(1)+"';\n"; app_js=app_js.replace(m.group(0),'')
govde=re.search(r'<body>(.*?)<script>',h,re.S).group(1)
header=re.search(r'<header>.*?</header>',govde,re.S).group(0)
main=re.search(r'<main>(.*?)</main>',govde,re.S).group(1)
extra=govde[govde.index('</main>')+7:]  # footer vb.
footer0=re.search(r'<footer>(.*?)</footer>',extra,re.S).group(1)
DOSYA={'ana':'index.html','sinav':'sinav-simulasyonu.html','hiz':'klavye-hiz-testi.html','ders':'klavye-dersleri.html','kelime':'kelime-egzersizi.html','hata':'zayif-tus-ve-kelime.html','okuma':'hizli-okuma.html','oyun':'klavye-oyunlari.html','taban':'adliye-taban-puanlari.html','ist':'istatistik.html','arac':'araclar.html','ayar':'ayarlar.html','maas':'memur-maasi-ne-eder.html','sure':'adli-sure-hesaplama.html','dilekce':'dilekce-sablonlari.html'}
def nav_yap(aktif):
    def f(mm):
        s=mm.group(1); return '<a data-s="%s" href="%s"%s%s%s>%s</a>'%(s,DOSYA[s],mm.group(2) or '',' class="on"' if s==aktif else '',' aria-current="page"' if s==aktif else '',mm.group(3))
    x=re.sub(r'<button data-s="(\w+)"(?: class="on")?( title="[^"]*")?>(.*?)</button>',f,header)
    def ik(p): return '<svg class="ni" viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>'%p
    ek=''.join('<a href="%s"%s>%s<span class="nl">%s</span>%s</a>'%(h,' class="on" aria-current="page"' if aktif==h else '',ik(p),t,r) for h,p,t,r in [('adliyeler.html','M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z','İllere Göre Tabanlar',''),('zabit-katipligi-alimi-sartlar-ve-surec.html','M9 11l2 2 4-4M5 4h14v16H5z','Alım Şartları',''),('klavye-sinavi-degerlendirme-kriterleri.html','M5 4h14v16H5zM9 9h6M9 13h6M9 17h3','Hata Nasıl Sayılır?','<span class="nr">Yeni</span>'),('zabit-katipligi-sozlu-sinav-sorulari.html','M4 5h16v11H9l-5 4z','Sözlü Sorular','<span class="nr">Yeni</span>')])
    x=re.sub(r'(<a data-s="taban".*?</a>)',lambda m:m.group(1)+ek,x,count=1,flags=re.S)
    return x.replace('<div class="logo" data-git="ana" style="cursor:pointer">','<a class="logo" href="index.html" style="text-decoration:none;color:#fff">').replace('</small></b></div>\n <button id="menuAc"','</small></b></a>\n <button id="menuAc"')
YASAL='<p><a href="zabit-katipligi-alimi-sartlar-ve-surec.html">Alım şartları ve süreç</a> · <a href="klavye-sinavi-degerlendirme-kriterleri.html">Hatalar nasıl sayılır?</a> · <a href="zabit-katipligi-sozlu-sinav-sorulari.html">Sözlü sınav soruları</a> · <a href="adliyeler.html">Adliye ve il tabanları</a> · <a href="2026-icra-katipligi-taban-puanlari.html">2026 icra kâtipliği tabanları</a></p><p><a href="hakkinda-ve-iletisim.html">Hakkında ve iletişim</a> · <a href="gizlilik-ve-cerez.html">Gizlilik ve çerez politikası</a> · <a href="kullanim-sartlari.html">Kullanım şartları</a></p>'
u=json.loads(re.search(r'var u=(\[.*?\]);var o=\[\]',veri_js,re.S).group(1))
def sade(t): 
    t=t.lower().replace('i̇','i'); return re.sub(r'[^a-zçğıöşüâîû\s]','',t)
def set_listesi(yil):
    xs=sorted([x for x in u if yil in x['y']],key=lambda x:x['n'])
    li=''.join('<li><b>Metin %d</b> (%d kelime): %s…</li>'%(x['n'],len(x['m'].split()),html.escape(' '.join(sade(x['m']).split()[:10]))) for x in xs)
    return len(xs),'<ol class="soluk" style="padding-left:20px">'+li+'</ol>'
K='3 dakikada en az 90 doğru kelime, yanlış kelime oranı en çok yüzde 25, en çok 21 atlanan kelime'
S=[] # (dosya,bolum,ek_attr,title,desc,h1,icerik,index)
def ekle(dosya,bolum,title,desc,h1,icerik,attr='',idx=True): S.append((dosya,bolum,attr,title,desc,h1,icerik,idx))
ekle('index.html','ana','Kâtip Klavye: Zabıt Kâtipliği Klavye Sınavı Çalışma Sitesi','Zabıt, icra ve cezaevi kâtipliği uygulamalı klavye sınavına hazırlık: çıkmış sınav metinleri, geri sayımlı sınav modu, hata analizi ve adliye taban puanları. Ücretsiz, kayıt gerekmez.','Kâtiplik klavye sınavına hazırlık',
 '<p>Kâtip Klavye; zabıt kâtipliği, icra kâtipliği ve cezaevi kâtipliği (büro personeli) uygulamalı sınavına hazırlananlar için yapılmış bir çalışma sitesidir. Sınav kuralı açıktır: '+K+'. Burada bu kuralla, sınavdaki gibi küçük harfli ve noktalamasız metinlerle çalışırsınız.</p><p>Sitede <a href="sinav-simulasyonu.html">sınav simülasyonu</a>, <a href="zabit-katipligi-2026-sinav-metinleri.html">çıkmış sınav metinleri</a>, <a href="klavye-dersleri.html">F ve Q klavye dersleri</a>, <a href="klavye-hiz-testi.html">hız testi</a> ve <a href="adliye-taban-puanlari.html">adliyelerin kaç kelime ve kaç KPSS ile kapattığını gösteren tablo</a> bulunur. Üyelik yoktur; sonuçlarınız yalnızca kendi tarayıcınızda saklanır.</p>')
ekle('dilekce-sablonlari.html','dilekce','Dilekçe Şablonları: Mazeret, Feragat, Mal Beyanı, Adres Bildirme | Kâtip Klavye','156 ücretsiz dilekçe şablonu: savcılığa şikâyet, boşanma, nafaka, tahliye, işe iade, icra itirazı, istinaf, temyiz, tutukluluğa itiraz, miras, belediye, okul ve adliye personeli dilekçeleri. Soruları cevaplayın, dilekçeniz hazır.','Dilekçe şablonları',
 '<p>Mahkeme kalemine verilen usule ilişkin basit talepler için hazır şablonlar: duruşma mazeret dilekçesi, belge örneği (suret) talebi, dosya inceleme talebi, adres bildirme, cevap dilekçesi için ek süre talebi, kesinleşme şerhi talebi, gider avansı ve teminat iadesi, davadan feragat, şikâyetten vazgeçme, dosya hakkında bilgi isteme, duruşmanın öne alınması, adres araştırması, mal beyanı ve adli emanetteki eşyanın iadesi talebi.</p><p>Adliye personeli için de şablonlar bulunur: mazeret izni, aylıksız izin, görev yeri değişikliği, kadro-derece ve terfi hesabının incelenmesi, sigortalı hizmetlerin değerlendirilmesi ve disiplin cezasının özlük dosyasından silinmesi talebi.</p><p>Formu doldurduğunuzda dilekçe metni tarayıcınızda oluşur; yazdıklarınız kaydedilmez ve hiçbir yere gönderilmez. Metni düzeltebilir, kopyalayabilir ya da yazdırıp PDF olarak kaydedebilirsiniz.</p><p>Şablonlar bilgi amaçlıdır ve hukuki danışmanlık değildir. Dava, cevap, itiraz ve kanun yolu dilekçeleri için bir avukata ya da baronun adli yardım bürosuna başvurun.</p>')
ekle('adli-sure-hesaplama.html','sure','Adli Süre Hesaplama: İstinaf, Temyiz, İtiraz Son Günü | Kâtip Klavye','Tebliğ tarihini girin; istinaf, temyiz, itiraz ve cevap sürelerinin son gününü adli tatil, hafta sonu ve resmî tatillerle birlikte hesaplayın. Hukuk, ceza, icra ve idari yargı. Ücretsiz, kayıtsız.','Adli süre hesaplama',
 '<p>Bu araç; hukuk, ceza, icra ve idari yargıdaki en sık kullanılan sürelerin son gününü hesaplar: istinaf, temyiz, itiraz, cevap dilekçesi, ödeme emrine itiraz ve idari dava açma süresi. Hesabın her adımını ve dayandığı kanun maddesini gösterir.</p><p>Adli tatil (20 Temmuz - 31 Ağustos), hafta sonu ve resmî tatiller ile e-tebligatta beş günlük kural hesaba katılır. Kuralın tartışmalı olduğu durumlarda erken olan tarih gösterilir.</p><p>Araç bilgi amaçlıdır ve hukuki danışmanlık değildir. Kesin süre için kararınızdaki kanun yolu açıklamasını, dosyanızı ve güncel mevzuatı esas alın.</p>')
ekle('sinav-simulasyonu.html','sinav','Kâtiplik Klavye Sınavı Simülasyonu: 3 Dakika, 90 Kelime | Kâtip Klavye','Gerçek sınav kurallarıyla kâtiplik klavye denemesi: geri sayımlı sınav modu, işaretsiz yazma, sınav salonu sesi ve metin üzerinde hata incelemesi.','Kâtiplik klavye sınavı simülasyonu',
 '<p>Bu ekran uygulamalı sınavı taklit eder: metin üstte, yazma alanı altta durur ve süre 3 dakikadır. <b>Sınav modu</b> düğmesi 5’ten geri sayar, süreyi kendiliğinden başlatır ve işaretlemeyi kapatır. Süre bitince sonucunuz üç ölçüte göre değerlendirilir: '+K+'.</p><p>Çalışırken kelime işaretlemeyi açabilir, yazı tipini ve boyutunu değiştirebilir, imlalı ya da imlasız metin seçebilirsiniz. Sınav heyecanına alışmak için kalabalık bir salondaki klavye seslerini de açabilirsiniz.</p>')
for tur,dosya,ad,ek in (('zabit','zabit-katipligi-klavye-sinavi.html','Zabıt Kâtipliği','Adalet Bakanlığı Memur Sınav, Atama ve Nakil Yönetmeliğine göre zabıt kâtibi adayları uygulama sınavında bilgisayarla üç dakikada yanlışsız en az doksan kelime yazmak zorundadır.'),
                        ('icra','icra-katipligi-klavye-sinavi.html','İcra Kâtipliği','İcra kâtipliği alımlarında da uygulama sınavı yapılır; adayın üç dakikada yanlışsız ve tekrarsız en az doksan kelime yazması gerekir. 2026 alımında 65 adalet komisyonu toplam 900 icra kâtibi aldı; taban Nevşehir\'de 140 kelimeye çıktı, Batman ve Sivas\'ta 97 kelimede kaldı. <a href="2026-icra-katipligi-taban-puanlari.html">Komisyon komisyon 2026 icra kâtipliği tabanları</a>.'),
                        ('cte','cezaevi-katibi-klavye-sinavi.html','Cezaevi Kâtipliği','Ceza infaz kurumu kâtibi (büro personeli) alımlarında uygulamalı sınav, Bakanlığın Onparmak Klavye Programı ile 180 saniye üzerinden yapılır.')):
    ekle(dosya,'sinav',ad+' Klavye Sınavı Çalışma ve Deneme | Kâtip Klavye',ad+' uygulamalı klavye sınavına hazırlık: 3 dakikalık deneme sınavı, sınav modu, hata analizi ve çıkmış metinler.',ad+' klavye sınavına hazırlık',
     '<p>'+ek+' Değerlendirmede kelime bazlı sonuç esas alınır: '+K+'. Bu ölçütler Bakanlığın yayımladığı <a href="klavye-sinavi-degerlendirme-kriterleri.html">değerlendirme kriterlerinden</a> alınmıştır; başvurduğunuz ilanı ayrıca okuyun.</p><p>Bu sayfada sınav türü “'+ad+'” olarak seçili açılır. Deneme bitince sonucunuz aynı ölçütlerle değerlendirilir ve hatalarınız metin üzerinde gösterilir.</p>','data-tur="%s"'%tur)
for yil in (2026,2025,2023,2022,2021):
    n,li=set_listesi(yil)
    ekle('zabit-katipligi-%d-sinav-metinleri.html'%yil,'sinav','%d Zabıt Kâtipliği Çıkmış Klavye Sınavı Metinleri (%d Metin) | Kâtip Klavye'%(yil,n),'%d zabıt kâtipliği uygulamalı sınavında yayımlanan %d metinle 3 dakikalık klavye denemesi yapın; sonucunuzu sınav ölçütleriyle görün.'%(yil,n),'%d zabıt kâtipliği çıkmış sınav metinleri'%yil,
     '<p>%d yılı zabıt kâtipliği uygulamalı sınavı için Adalet Bakanlığı Personel Genel Müdürlüğünün yayımladığı %d metin aşağıdadır. Üstteki “Metin” listesinden birini seçip 3 dakikalık deneme yapabilirsiniz.</p>'%(yil,n)+li,'data-set="c%d"'%yil)
ekle('klavye-hiz-testi.html','hiz','Klavye Hız Testi: Dakikada Kaç Kelime Yazıyorsunuz? | Kâtip Klavye','1, 2, 3 ve 5 dakikalık Türkçe klavye hız testi. Sınav metinlerinde en sık geçen kelimelerle ve hukuk terimleriyle ölçün.','Klavye hız testi','<p>Hız testi, dakikada kaç doğru kelime yazdığınızı ölçer. Kâtiplik sınavında baraj 3 dakikada 90 kelime, yani dakikada 30 kelimedir. Kelime türü olarak sınav metinlerinde en sık geçen kelimeleri, hukuk terimlerini ya da genel kelimeleri seçebilirsiniz.</p>')
ekle('klavye-dersleri.html','ders','F Klavye ve Q Klavye On Parmak Dersleri | Kâtip Klavye','Adım adım F klavye ve Q klavye on parmak dersleri: ekranda parmak gösteren klavye, yıldızlı 20 adım ve zayıf tuşunuza göre uyarlanan akıllı çalışma. Ücretsiz, kayıt gerekmez.','F ve Q klavye dersleri','<p>Adım adım on parmak bölümünde her adımda iki yeni tuş öğrenilir; ekrandaki klavye hangi tuşa hangi parmakla basılacağını gösterir. Akıllı çalışma, en yavaş ve en çok hata yaptığınız tuşu bulup o tuşun geçtiği kelimeleri verir. Serbest dersler temel sıradan başlar; üst sıra, alt sıra ve tüm harflerle devam eder. Ardından hukuk terimleri ile rakam ve sayı çalışması gelir. Klavye düzenini Ayarlar bölümünden F ya da Q olarak seçebilirsiniz.</p>')
ekle('kelime-egzersizi.html','kelime','Kelime Egzersizi: Sınav Metinlerinde En Sık Geçen Kelimeler | Kâtip Klavye','Kâtiplik sınav metinlerinde en sık geçen kelimeleri, hukuk terimlerini ve uzun kelimeleri art arda yazarak çalışın.','Kelime egzersizi','<p>Bir kelimeyi art arda birkaç kez yazmak, o kelimeyi parmak hafızasına yerleştirmenin en hızlı yoludur. Listeler çıkmış sınav metinlerindeki kelime sıklığına göre hazırlanmıştır.</p>')
ekle('zayif-tus-ve-kelime.html','hata','Zayıf Tuş ve Hatalı Kelime Çalışması | Kâtip Klavye','En çok hata yaptığınız tuşları ve kelimeleri görün; yalnızca onlarla çalışın.','Zayıf tuş ve kelime çalışması','<p>Her denemede yanlış bastığınız tuşlar ve yanlış yazdığınız kelimeler burada birikir. Klavye haritası hangi harflerde zorlandığınızı gösterir; tek düğmeyle yalnızca o harfleri içeren kelimelerle çalışırsınız.</p>')
ekle('hizli-okuma.html','okuma','Hızlı Okuma Testi ve Kelime Akışı Egzersizi | Kâtip Klavye','Okuma hızınızı ölçün ve kelime akışı egzersiziyle geliştirin. Metni hızlı okuyan, hızlı yazar.','Hızlı okuma','<p>Klavye sınavında metni gözle takip edip yazarsınız; okuma hızınız yazma hızınızı doğrudan etkiler. Okuma hızı testi dakikada kaç kelime okuduğunuzu ölçer, kelime akışı egzersizi gözünüzü hızlı okumaya alıştırır.</p>')
ekle('klavye-oyunlari.html','oyun','Klavye Oyunları: Uzay Savunması ve Adliye Rallisi | Kâtip Klavye','Oynarken klavye öğrenin: bölüm bölüm ilerleyen Uzay Savunması ve sınav metniyle yarışılan Adliye Rallisi. F ve Q klavye.','Klavye oyunları','<p>Uzay Savunması’nda harfleri sırayla öğrenir, kelimeleri yazarak bölüm geçersiniz. Adliye Rallisi’nde sınav metnini kesintisiz yazarak 15 kelimeden 140 kelimeye kadar hızlanan rakiplerle yarışırsınız.</p>')
def plan_kutu(hedef=0,baslik=None):
    h=int(hedef or 0)
    b=baslik or ('Hedefin <b>%d kelime</b>. Klavye sanıldığı kadar zor değil'%h if h else 'Bu tabanlara yetişmek sanıldığı kadar zor değil')
    adim=[('1','İlk hafta','On parmak dersleriyle tuşların yerini öğren. Her gün 10 dakika yeter.','klavye-dersleri.html','Derse başla'),
          ('2','2. ve 3. hafta','Hız testinde yaz, yanlış yaptığın kelimelerle ayrıca çalış.','klavye-hiz-testi.html','Hız testi'),
          ('3','Sınava kadar','Haftada en az 3 kez 3 dakikalık sınav denemesi yap, kelime sayını takip et.','sinav-simulasyonu.html','Sınav denemesi'),
          ('★','Her gün','Bir gün bile atlama. Kısa ama düzenli çalışmak, haftada bir uzun çalışmaktan daha çok ilerletir.','klavye-oyunlari.html','Oyunla ısın')]
    s=''.join('<div style="display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-top:1px solid var(--cizgi)"><div style="flex:0 0 38px;height:38px;border-radius:50%%;background:#ffd43b;color:#12233a;font-weight:900;display:flex;align-items:center;justify-content:center">%s</div><div style="flex:1"><b>%s</b><br><span>%s</span><br><a href="%s">%s →</a></div></div>'%a for a in adim)
    return ('<div id="planKutu" class="planKutu" style="border:2px solid #ffd43b;border-radius:16px;padding:18px 20px;margin:22px 0;background:rgba(255,212,59,.06)">'
      '<h2 style="margin-top:0">%s</h2>'
      '<p>Klavye bir yetenek değil, tekrarla gelen bir beceri. Herkes sıfırdan başlar; farkı <b>her gün</b> çalışmak yaratır.</p>%s'
      '<p style="margin:14px 0 0;display:flex;flex-wrap:wrap;gap:10px"><a class="btn" href="klavye-dersleri.html">Bugünkü 10 dakikayı başlat</a> <a class="btn gri" href="sinav-simulasyonu.html">Önce kelimemi ölçeyim</a></p>'
      '<p class="soluk" style="margin:8px 0 0">Ücretsiz, kayıt yok. F ve Q klavye. Site, çalıştığın günleri sayar ve üst üste kaç gün çalıştığını gösterir.</p></div>')%(b,s)

ekle('adliye-taban-puanlari.html','taban','Hangi Adliye Kaç Kelime ve Kaç KPSS ile Kapattı? | Kâtip Klavye','Zabıt ve icra kâtipliği alımlarında adliyelere göre klavye taban kelime sayıları ve KPSS taban puanları. Kelime sayınızı yazın, nerelere yettiğini görün.','Hangi adliye kaç kelime ve kaç KPSS ile kapattı?','<p>Bu tablo, geçmiş alımlarda her adliyeye giren son adayın klavye kelime sayısını ve KPSS puanını gösterir. Rakamlar resmî değildir; adayların bildirdiği sonuçlardan derlenmiştir. Kesin bilgi için başvurduğunuz adalet komisyonunun ilanına bakın.</p><p>Her adliyenin kendi sayfası da var: <a href="adliyeler.html">adliyelere göre taban kelime ve KPSS puanları</a>. İcra kâtipliği için: <a href="2026-icra-katipligi-taban-puanlari.html">2026 icra kâtipliği taban kelime ve KPSS puanları (65 komisyon)</a>.</p>'+plan_kutu())
ekle('araclar.html','arac','Kâtiplik Sınavı Araçları: Baraj Hedefi, Hız Çevirici, Kalan Gün | Kâtip Klavye','Baraja ne kadar kaldığını görün, kelime hızını vuruşa çevirin, sınava kalan günü sayın.','Araçlar','<p>Baraj hedefi son sınav denemelerinizin ortalamasını barajla karşılaştırır. Hız çevirici dakikadaki kelime sayısını 3 dakikalık toplama ve yaklaşık vuruşa çevirir.</p>')
ekle('istatistik.html','ist','İstatistik | Kâtip Klavye','Deneme geçmişiniz ve gelişim grafiğiniz.','İstatistik','',idx=False)
ekle('ayarlar.html','ayar','Ayarlar | Kâtip Klavye','Klavye düzeni, süre, baraj ve görünüm ayarları.','Ayarlar','',idx=False)
BUGUN=datetime.date.today().isoformat()
def kafa(title,desc,dosya,idx=True):
    can='<link rel="canonical" href="%s/%s">\n'%(SITE_URL,'' if dosya=='index.html' else dosya[:-5] if dosya.endswith('.html') else dosya) if SITE_URL else ''
    return '<!DOCTYPE html>\n<html lang="tr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n<meta name="description" content="%s">\n%s%s<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:type" content="website">\n<link rel="stylesheet" href="app.css">\n</head>\n'%(html.escape(title),html.escape(desc,True),can,'' if idx else '<meta name="robots" content="noindex">\n',html.escape(title,True),html.escape(desc,True))
shutil.rmtree(CIKTI,ignore_errors=True); os.makedirs(CIKTI)
open(CIKTI+'/app.css','w',encoding='utf-8').write(css+'\n#seoMetin h1{font-size:22px}\n.yazi{max-width:820px}.yazi h1{font-size:26px}.yazi h2{font-size:19px;margin-top:22px}\n')
open(CIKTI+'/veri-metinler.js','w',encoding='utf-8').write(veri_js); open(CIKTI+'/app.js','w',encoding='utf-8').write(app_js); open(CIKTI+'/ses.js','w',encoding='utf-8').write(ses_js)
for dosya,bolum,attr,title,desc,h1,icerik,idx in S:
    seo='<div class="kart" id="seoMetin"><h1>%s</h1>%s</div>'%(html.escape(h1),icerik) if icerik else ''
    sayfa=kafa(title,desc,dosya,idx)+'<body data-site="1" data-bolum="%s" %s>\n@@TS@@%s\n<main>%s\n%s\n</main>\n<footer>%s%s</footer>\n<script src="veri-metinler.js"></script>\n<script src="app.js"></script>\n</body>\n</html>\n'%(bolum,attr,nav_yap(bolum),main,seo,footer0,YASAL)
    open(os.path.join(CIKTI,dosya),'w',encoding='utf-8').write(sayfa)
# ---- yasal sayfalar (uygulama kodu olmadan)
KUCUK="<script>try{var v=JSON.parse(localStorage.getItem('katipKlavye_v1')||'{}');if(v.tema==='koyu')document.body.classList.add('koyu');}catch(e){}document.getElementById('menuAc').addEventListener('click',function(){document.querySelector('nav').classList.toggle('acik');});</script>"
def yasal(dosya,title,desc,govde_html):
    open(os.path.join(CIKTI,dosya),'w',encoding='utf-8').write(kafa(title,desc,dosya)+'<body>\n@@TS@@%s\n<main><div class="kart yazi">%s<p class="soluk">Son güncelleme: %s</p></div></main>\n<footer>%s%s</footer>\n@@TY@@%s\n</body>\n</html>\n'%(nav_yap(''),govde_html,BUGUN,footer0,YASAL,KUCUK))
yasal('hakkinda-ve-iletisim.html','Hakkında ve İletişim | Kâtip Klavye','Kâtip Klavye nedir, kim işletir, nasıl iletişim kurulur.',
 '<h1>Hakkında ve iletişim</h1><p>Kâtip Klavye; zabıt kâtipliği, icra kâtipliği ve cezaevi kâtipliği uygulamalı klavye sınavına hazırlananlar için hazırlanmış bağımsız bir çalışma sitesidir. Adalet Bakanlığı ya da başka bir resmî kurumla bağlantısı yoktur.</p><h2>Site sahibi</h2><p>'+SIRKET+'<br>'+ADRES+'</p><h2>İletişim</h2><p>Görüş, hata bildirimi ve içerik düzeltme talepleri için: '+ILET+'</p><h2>İçerik ve veriler</h2><p>“Çıkmış” etiketli metinler Adalet Bakanlığı Personel Genel Müdürlüğünün uygulamalı sınavlar için yayımladığı metinlerdir. Diğer metinler çalışma amacıyla yazılmış özgün metinlerdir. Adliye taban kelime sayıları ve KPSS puanları resmî değildir; adayların bildirdiği sonuçlardan derlenmiştir ve hatalı olabilir. Yanlış olduğunu düşündüğünüz bir bilgiyi yukarıdaki adrese bildirebilirsiniz.</p>')
yasal('gizlilik-ve-cerez.html','Gizlilik ve Çerez Politikası | Kâtip Klavye','Kâtip Klavye hangi verileri saklar, çerez kullanır mı.',
 '<h1>Gizlilik ve çerez politikası</h1><h2>Hangi veriler saklanır?</h2><p>Sitede üyelik yoktur; ad, e-posta ya da telefon gibi kişisel bilgi istenmez. Deneme sonuçlarınız, hatalı kelimeleriniz ve ayarlarınız yalnızca kullandığınız tarayıcının yerel depolama alanında tutulur. Aşağıda anlatılan isteğe bağlı sıralama dışında bu veriler sunucularımıza gönderilmez ve başka cihazlarda görünmez.</p><h2>Verilerimi nasıl silerim?</h2><p>İstatistik bölümündeki “Tüm geçmişi sil” ve Zayıf Tuş ve Kelime bölümündeki temizleme düğmeleriyle silebilirsiniz. Tarayıcınızın site verilerini temizlemesi de tüm kayıtları kaldırır.</p><h2>Dilekçe şablonları ve hesaplayıcılar</h2><p>Dilekçe şablonlarına ve adli süre hesaplayıcıya yazdığınız bilgiler (ad, adres, kimlik numarası, hesap bilgisi, tarihler) yalnızca tarayıcınızda işlenir. Bu bilgiler kaydedilmez, sunucularımıza gönderilmez ve sayfayı kapattığınızda silinir.</p><h2>Haftalık sıralama</h2><p>Sınav simülasyonu sonucunuzu haftalık sıralamaya göndermek tamamen isteğe bağlıdır. “Sonucumu gönder” düğmesine basarsanız yalnızca yazdığınız rumuz ile doğru ve yanlış kelime sayınız sunucumuza kaydedilir ve sıralamada herkese görünür. Gerçek adınızı yazmanız gerekmez. Art arda gönderimi sınırlamak için bağlantı adresinizden üretilen geri döndürülemez bir özet bir dakika tutulur, sonra silinir. Sıralama her hafta sıfırlanır; eski haftaların kayıtları en geç 60 gün içinde silinir. Rumuzunuzun silinmesini isterseniz iletişim adresine yazabilirsiniz.</p><h2>Ziyaret istatistiği</h2><p>Sitede kaç kişinin hangi sayfayı ziyaret ettiğini görmek için Cloudflare Web Analytics kullanılır. Bu hizmet çerez kullanmaz, tarayıcınızda iz bırakmaz ve ziyaretçileri tek tek tanımlamaz; yalnızca sayfa görüntüleme sayısı, yönlendiren site, ülke ve tarayıcı türü gibi toplu bilgiler tutulur.</p><h2>Reklamlar ve çerezler</h2><p>Kâtip Klavye’nin kendisi çerez kullanmaz. Sitede Google AdSense reklam hizmeti yer alır. Google ve iş ortakları, reklam göstermek, reklamların kaç kez görüntülendiğini ölçmek ve kötüye kullanımı önlemek için tarayıcınıza çerez yerleştirebilir ve IP adresi, tarayıcı türü gibi bilgileri işleyebilir. Bu çerezler, bu siteye ve başka sitelere yaptığınız ziyaretlere göre size ilgi alanına dayalı reklam gösterilmesinde de kullanılabilir.</p><p>Kişiselleştirilmiş reklamları <a href="https://adssettings.google.com" rel="noopener" target="_blank">Google Reklam Ayarları</a> sayfasından kapatabilirsiniz. Google’ın iş ortağı sitelerden gelen verileri nasıl kullandığı <a href="https://policies.google.com/technologies/partner-sites?hl=tr" rel="noopener" target="_blank">bu sayfada</a> açıklanır. Çerezleri tarayıcı ayarlarınızdan silebilir ya da engelleyebilirsiniz; bu durumda site çalışmaya devam eder. Deneme sonuçlarınız, dilekçe ve hesaplayıcılara yazdıklarınız reklam hizmetiyle paylaşılmaz.</p><h2>Üçüncü taraf bağlantıları</h2><p>Sitede resmî kurum sayfalarına bağlantılar bulunur. Bu sitelerin gizlilik uygulamalarından Kâtip Klavye sorumlu değildir.</p><h2>Veri sorumlusu ve iletişim</h2><p>'+SIRKET+EK+'</p>')
yasal('kullanim-sartlari.html','Kullanım Şartları | Kâtip Klavye','Kâtip Klavye kullanım şartları ve sorumluluk sınırları.',
 '<h1>Kullanım şartları</h1><h2>Hizmetin niteliği</h2><p>Kâtip Klavye bir çalışma aracıdır. Buradaki deneme sonuçları gerçek sınav sonucunuzu garanti etmez. Puanlama, Bakanlığın yayımladığı değerlendirme kriterleri esas alınarak hazırlanmıştır; ancak resmî sınav programıyla birebir aynı sonucu vereceği taahhüt edilmez.</p><h2>Bilgilerin doğruluğu</h2><p>Sınav kuralları, süre ve baraj bilgileri resmî ilan ve yönetmeliklerden derlenmiştir ve değişebilir. Adliye taban kelime sayıları ve KPSS puanları resmî değildir. Başvuru ve tercih kararlarınızı vermeden önce ilgili adalet komisyonunun ve Bakanlığın güncel ilanlarını esas alın.</p><h2>Sorumluluk</h2><p>Site “olduğu gibi” sunulur. Sitedeki bilgilere dayanarak verilen kararlardan doğabilecek sonuçlardan site sahibi sorumlu tutulamaz.</p><h2>Kullanım</h2><p>Siteyi kişisel çalışma amacıyla kullanabilirsiniz. Sitenin işleyişini bozacak, otomatik yollarla içerik toplayacak ya da başkalarının kullanımını engelleyecek davranışlar yasaktır.</p><h2>Değişiklikler</h2><p>Bu şartlar güncellenebilir; güncel metin bu sayfada yayımlanır.</p><h2>İletişim</h2><p>'+SIRKET+EK+'</p>')
yasal('404.html','Sayfa bulunamadı | Kâtip Klavye','Aradığınız sayfa bulunamadı.','<h1>Sayfa bulunamadı</h1><p>Aradığınız sayfa taşınmış ya da hiç olmamış olabilir. <a href="index.html">Ana sayfaya dönün</a> ya da <a href="sinav-simulasyonu.html">sınav simülasyonunu açın</a>.</p>')

# ---- adliye sayfalari (taban verilerinden otomatik)
def _dizi(ad):
    i=app_js.index(ad); j=app_js.index('[[',i); d=0
    for k in range(j,len(app_js)):
        c=app_js[k]
        if c=='[': d+=1
        elif c==']':
            d-=1
            if d==0: return json.loads(app_js[j:k+1])
T26=_dizi('var TABAN26='); _tb=app_js[app_js.index('var TB={'):]
def _tbl(k): 
    global _tb
    i=_tb.index('\n'+k+':{'); j=_tb.index('[[',i); d=0
    for q in range(j,len(_tb)):
        c=_tb[q]
        if c=='[': d+=1
        elif c==']':
            d-=1
            if d==0: return json.loads(_tb[j:q+1])
K25=_tbl('k25'); KP26=_tbl('kp26'); MOD=_tbl('mod'); I21=_tbl('i21')
ICRA26_R="""Adana|6|127|TC|TC|TC
Afyonkarahisar|1|115|81.34|80.82|79.62
Ağrı|1|TC|82.83|80.64|76.6
Aksaray|1|139|80.96|80.52|78.68
Ankara|31|139|81.51|80.04|79.97
Antalya|21|137|77.2|76.27|77.26
Ardahan|3|134|73.03|73.67|73.26
Artvin|4|125|73.19|73.7|74.28
Aydın|7|TC|75.86|75.39|76.3
Balıkesir|13|130|76.49|74.63|75.59
Batman|2|97|78.42|82.2|78.09
Bilecik|4|134|74.55|74.71|74.86
Bingöl|3|TC|78.59|78.65|76.46
Bitlis|3|110|77.79|75.76|73.6
Bolu|2|122|78.35|77.72|78.88
Burdur|1|112|80.36|77.42|79.32
Bursa|20|139|78.5|77.42|77.07
Çanakkale|7|122|71.31|73.28|73.67
Çankırı|2|TC|78.54|78.3|77.8
Denizli|9|129|79.16|75.44|76.86
Diyarbakır|23|126|79.62|79.5|76.89
Edirne|3|TC|73.07|72.61|72.15
Erzincan|3|109|77.14|76.18|76.61
Erzurum|3|134|84.28|79.29|79.49
Eskişehir|1|132|85.58|82.13|81.5
Gaziantep|2|104|82.96|82.73|81.67
Giresun|2|123|78.03|77.73|80.22
Hakkari|1|TC|80.21|81.5|75.27
Hatay|6|124|78.47|79.51|77.91
Iğdır|2|110|75.9|78.44|74.24
Isparta|2|TC|80.09|76.43|77.55
Bakırköy|80|130|70|70|70
Gaziosmanpaşa|15|125|TC|TC|TC
İstanbul|200|134|TC|TC|TC
İstanbul Anadolu|191|135|70|70.42|70
Küçükçekmece|15|124|70.06|72.09|70.48
İzmir|34|135|76.73|75.89|75.88
Kahramanmaraş|2|110|81.51|81.36|80.6
Kars|3|122|74.53|77.57|75.14
Kastamonu|2|TC|78.04|77.62|78.37
Kırklareli|6|121|70.03|70.1|70.2
Kilis|1|131|81.81|78.77|78.87
Kocaeli|12|133|74.78|74.62|74.51
Konya|5|118|81.32|79.76|79.91
Kütahya|1|112|79.73|77.9|80.48
Manisa|7|133|79.29|78.51|79.01
Mardin|12|113|72.32|76.42|73.36
Mersin|5|TC|TC|TC|TC
Muğla|14|132|74.93|73.93|74.42
Muş|2|105|78.6|77.33|75.24
Nevşehir|3|140|79.39|79.72|80.29
Niğde|4|139|79.39|77.43|76.95
Ordu|5|120|79.85|80.95|80.89
Rize|1|131|79.92|79.88|79.36
Sakarya|8|133|77.16|75.86|75.7
Siirt|1|TC|80.61|82.05|76.73
Sivas|3|97|80.65|80.81|80.12
Şanlıurfa|37|128|77.02|77.7|75.38
Şırnak|4|113|73.34|78.41|74.32
Tekirdağ|14|131|73.84|73.03|73.93
Trabzon|6|123|78.13|76.62|80.07
Uşak|1|TC|80.09|80.85|80.7
Van|13|115|78.2|77.47|75.1
Yozgat|2|119|80.83|79.59|77.46
Zonguldak|2|TC|77.88|79.41|79.02"""
I26={}
for _l in ICRA26_R.splitlines():
    _v=_l.split("|"); I26[{"Afyonkarahisar":"Afyon"}.get(_v[0],_v[0])]=_v
def slug(s):
    s=s.replace('İ','i').replace('I','i').lower()
    for a,c in zip('çğıöşüâîû','cgiosuaiu'): s=s.replace(a,c)
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def temel(ad):
    ad=ad.replace('Afyonkarahisar','Afyon').replace('Doğubeyazıt','Doğubayazıt')
    m=re.match(r'^(.*?)\s*\((Genel|Öncelikli)\)$',ad)
    return (m.group(1),m.group(2)) if m else (ad,'')
A={}
def al(ad):
    return A.setdefault(ad,{'ad':ad,'k26':None,'kp26':None,'k25':[],'mod':None,'i21':None})
for x in T26: al(temel(x[0])[0])['k26']=(x[1],x[2])
for x in KP26: al(temel(x[0])[0])['kp26']=x[1:4]
for x in K25:
    a,tur=temel(x[0]); al(a)['k25'].append({'tur':tur or 'Genel','kon':x[1],'kel':x[2],'kp':x[3:6],'yak':x[6]})
for x in MOD:
    if x[0] in A: A[x[0]]['mod']=x[1]
for x in I21:
    if x[0] in A: A[x[0]]['i21']=(x[1],x[3])
def tamad(ad):
    ad='Afyonkarahisar' if ad=='Afyon' else ad
    return ad[:-4]+' Bölge Adliye Mahkemesi' if ad.endswith(' BAM') else (ad[:-4]+' Bölge İdare Mahkemesi' if ad.endswith(' BİM') else ad+' Adliyesi')
def vg(v): return '—' if v is None else ('%.2f'%v).replace('.',',')
def dosya_ad(ad):
    ad='Afyonkarahisar' if ad=='Afyon' else ad
    return (slug(ad[:-4])+'-bolge-adliye-mahkemesi' if ad.endswith(' BAM') else slug(ad)+'-adliyesi')+'-zabit-katipligi-taban-puani.html'
ADL=sorted(A.values(),key=lambda r:slug(r['ad']))
UYARI='<p class="soluk"><b>Bu rakamlar resmî değildir.</b> Adayların ve sınav hazırlık hesaplarının paylaştığı sonuçlardan derlenmiştir, hatalı ya da eksik olabilir. Başvuru kararınızı vermeden önce ilgili adalet komisyonunun kendi ilanına bakın. Yanlış gördüğünüz bir rakamı '+(EPOSTA or 'bize')+' adresine bildirebilirsiniz.</p>'
ILCE={'Akşehir':'Konya','Alanya':'Antalya','Alaşehir':'Manisa','Anamur':'Mersin','Ankara Batı':'Ankara','Bafra':'Samsun','Bakırköy':'İstanbul','Bandırma':'Balıkesir','Bergama':'İzmir','Betüşşebap':'Şırnak','Beyşehir':'Konya','Biga':'Çanakkale','Birecik':'Şanlıurfa','Bismil':'Diyarbakır','Bodrum':'Muğla','Boğazlıyan':'Yozgat','Bolvadin':'Afyonkarahisar','Boyabat':'Sinop','Burhaniye':'Balıkesir','Çarşamba':'Samsun','Çerkezköy':'Tekirdağ','Çeşme':'İzmir','Ceyhan':'Adana','Cizre':'Şırnak','Çorlu':'Tekirdağ','Develi':'Kayseri','Dinar':'Afyonkarahisar','Doğubayazıt':'Ağrı','Dörtyol':'Hatay','Elbistan':'Kahramanmaraş','Elmalı':'Antalya','Erbaa':'Tokat','Erciş':'Van','Ereğli':'Zonguldak','Ergani':'Diyarbakır','Ermenek':'Karaman','Fatsa':'Ordu','Fethiye':'Muğla','Gaziosmanpaşa':'İstanbul','Gebze':'Kocaeli','Gemlik':'Bursa','Hınıs':'Erzurum','İnebolu':'Kastamonu','İnegöl':'Bursa','İskenderun':'Hatay','İslahiye':'Gaziantep','İstanbul Anadolu':'İstanbul','Kadirli':'Osmaniye','Kahta':'Adıyaman','Karşıyaka':'İzmir','Keşan':'Edirne','Kırıkhan':'Hatay','Konya Ereğli':'Konya','Küçükçekmece':'İstanbul','Manavgat':'Antalya','Menemen':'İzmir','Merzifon':'Amasya','Midyat':'Mardin','Milas':'Muğla','Mustafakemalpaşa':'Bursa','Nazilli':'Aydın','Nizip':'Gaziantep','Oltu':'Erzurum','Patnos':'Ağrı','Polatlı':'Ankara','Reyhanlı':'Hatay','Salihli':'Manisa','Şebinkarahisar':'Giresun','Seydişehir':'Konya','Silifke':'Mersin','Silivri':'İstanbul','Siverek':'Şanlıurfa','Soma':'Manisa','Sungurlu':'Çorum','Tarsus':'Mersin','Tatvan':'Bitlis','Tavşanlı':'Kütahya','Torbalı':'İzmir','Turgutlu':'Manisa','Uludere':'Şırnak','Ünye':'Ordu','Vezirköprü':'Samsun','Viranşehir':'Şanlıurfa','Yalvaç':'Isparta','Yüksekova':'Hakkari','Zile':'Tokat'}
def il_of(ad):
    b=ad[:-4] if ad.endswith((' BAM',' BİM')) else ad
    b='Afyonkarahisar' if b=='Afyon' else b
    return ILCE.get(b,b)
def il_dosya(il): return slug(il)+'-zabit-katipligi-taban-puanlari.html'
ADL_URL=[]
for n,r in enumerate(ADL):
    ad=r['ad']; T=tamad(ad); cum=[]; sat=''
    if r['k26']:
        cum.append('2026 alımında %s <b>%s%d kelime</b> ile kapattı'%(T,'yaklaşık ' if r['k26'][1] else '',r['k26'][0]))
    kp=r['kp26']
    if r['k26'] or kp:
        sat+='<tr><td><b>2026</b></td><td>—</td><td class="buyuk">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'%((('≈ ' if r['k26'][1] else '')+str(r['k26'][0])+' <small>kelime</small>') if r['k26'] else '—',vg(kp[0]) if kp else '—',vg(kp[1]) if kp else '—',vg(kp[2]) if kp else '—')
    for z in r['k25']:
        sat+='<tr><td><b>2025</b>%s</td><td>%s</td><td class="buyuk">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'%(' <small>(öncelikli)</small>' if z['tur']=='Öncelikli' else '',('%d kişi'%z['kon']) if z['kon'] else '—',(('≈ ' if z['yak'] else '')+'%d <small>kelime</small>'%z['kel']) if z['kel'] else '—',vg(z['kp'][0]),vg(z['kp'][1]),vg(z['kp'][2]))
    g25=[z for z in r['k25'] if z['tur']=='Genel' and z['kel']]
    if g25: cum.append('2025 alımında <b>%d kelime</b> ile kapatmıştı'%g25[0]['kel'])
    if r['k26'] and g25:
        f=r['k26'][0]-g25[0]['kel']; cum.append('yani taban bir yılda %s'%('%d kelime yükseldi'%f if f>0 else ('%d kelime düştü'%-f if f<0 else 'değişmedi')))
    en=min([x for x in [r['k26'][0] if r['k26'] else None]+[z['kel'] for z in r['k25'] if z['tur']=='Genel'] if x] or [0])
    son=r['k26'][0] if r['k26'] else (g25[0]['kel'] if g25 else 0)
    giris='<p>'+('; '.join(cum)+'.' if cum else T+' için elimizde klavye taban kelime sayısı yok.')+' Taban kelime, o adliyeye yerleşen son adayın uygulamalı sınavda 3 dakikada yazdığı doğru kelime sayısıdır. Baraj her yerde 90 kelimedir; kontenjan az, başvuru çok olduğunda taban barajın üstüne çıkar.</p>'
    ek=''
    if r['mod']: ek+='<h2>Sınavda kullanılan klavye</h2><p>%s uygulamalı sınavında kullanıldığı bildirilen klavye: <b>%s</b>. Sınavdaki klavyeye benzer bir klavyeyle çalışmak tuş hissine alışmanızı sağlar.</p>'%(T,html.escape(r['mod']))
    iv=I26.get(ad)
    if iv or r['i21']:
        ek+='<h2>İcra kâtipliği taban kelime ve KPSS</h2>'
        if iv:
            _t=lambda x:'veri yok' if x=='TC' else x.replace('.',',')
            ek+='<p>2026 icra kâtipliği alımında %s Adalet Komisyonu <b>%s kişi</b> aldı; son yerleşen aday <b>%s</b> yazdı. KPSS tabanları: lise (P94) %s, ön lisans (P93) %s, lisans (P3) %s.</p>'%(html.escape('Afyonkarahisar' if ad=='Afyon' else ad),iv[1],'kelime sayısı paylaşılmadı' if iv[2]=='TC' else iv[2]+' kelime',_t(iv[3]),_t(iv[4]),_t(iv[5]))
        if r['i21']: ek+='<p>2021 icra kâtipliği alımında bildirilen taban: <b>%d kelime</b>, KPSS %s.</p>'%(r['i21'][0],vg(r['i21'][1]))
        ek+='<p><a href="2026-icra-katipligi-taban-puanlari.html">65 komisyonun 2026 icra kâtipliği tabanları</a> · <a href="icra-katipligi-klavye-sinavi.html">İcra kâtipliği klavye denemesi</a></p>'
    hesap=''
    if son:
        hesap='<h2>Kelime sayınız yetiyor mu?</h2><div class="satir"><label>3 dakikada yazdığınız doğru kelime<input type="number" id="adK" min="0" max="400" placeholder="örnek: %d"></label></div><p id="adS" class="okuma">Kelime sayınızı yazın; %s son tabanıyla (%d kelime) karşılaştıralım.</p><script>document.getElementById("adK").addEventListener("input",function(){var n=Number(this.value)||0,t=%d,s=document.getElementById("adS");if(!n){s.textContent="Kelime sayınızı yazın.";return;}s.innerHTML=n>=t?"<b>Yetiyor.</b> Son tabanın "+(n-t)+" kelime üstündesiniz. Taban her alımda değişir; payınız ne kadar genişse o kadar iyi.":"<b>"+(t-n)+" kelime eksik.</b> Son taban "+t+" kelime. Sınav simülasyonunda bu hedefle çalışın."+(n<90?" Ayrıca 90 kelimelik barajın da altındasınız.":"");});</script>'%(son,T,son,son)
    onc=ADL[n-1]; snr=ADL[(n+1)%len(ADL)]
    govde='<h1>%s zabıt kâtipliği taban kelime ve KPSS puanı</h1>%s'%(T,giris)
    govde+='<p><a class="btn" href="sinav-simulasyonu.html">Kaç kelime yazdığını ölç (3 dakika)</a></p>'+hesap
    if sat: govde+='<div style="overflow-x:auto"><table><tr><th>Alım</th><th>Kontenjan</th><th>Kaç kelime ile kapattı</th><th>KPSS lise</th><th>KPSS önlisans</th><th>KPSS lisans</th></tr>%s</table></div>'%sat
    govde+=plan_kutu(son)+UYARI+ek
    govde+='<h2>Bu adliyeye hazırlanın</h2><p><a class="btn" href="sinav-simulasyonu.html">Sınav simülasyonunu başlat</a> <a class="btn gri" href="zabit-katipligi-2026-sinav-metinleri.html">Çıkmış sınav metinleri</a> <a class="btn gri" href="klavye-dersleri.html">Klavye dersleri</a></p>'
    govde+='<p class="soluk">Diğer adliyeler: <a href="%s">%s</a> · <a href="%s">%s</a> · <a href="%s">%s ilindeki adliyeler</a> · <a href="adliyeler.html">Bütün adliyeler</a> · <a href="adliye-taban-puanlari.html">Karşılaştırmalı tablo</a></p>'%(dosya_ad(onc['ad']),html.escape(tamad(onc['ad'])),dosya_ad(snr['ad']),html.escape(tamad(snr['ad'])),il_dosya(il_of(ad)),html.escape(il_of(ad)))
    bas='%s Zabıt Kâtipliği Taban Kelime ve KPSS Puanı | Kâtip Klavye'%T
    des='%s zabıt kâtipliği alımında kaç kelime ve kaç KPSS ile kapattı? %s Kelime sayınızı yazın, yetip yetmediğini görün.'%(T,re.sub('<[^>]+>','','; '.join(cum[:2]))+'.' if cum else '')
    if iv and iv[2]!='TC': des=des.replace(' Kelime sayınızı yazın',' 2026 icra kâtipliği tabanı %s kelime. Kelime sayınızı yazın'%iv[2])
    yasal(dosya_ad(ad),bas,des[:300],govde); ADL_URL.append(dosya_ad(ad))
_li=''.join('<li><a href="%s">%s</a>%s</li>'%(dosya_ad(r['ad']),html.escape(tamad(r['ad'])),(' — %s%d kelime'%('2026: ' if r['k26'] else '2025: ',r['k26'][0] if r['k26'] else [z['kel'] for z in r['k25'] if z['kel']][0])) if (r['k26'] or [z for z in r['k25'] if z['kel']]) else '') for r in ADL)
yasal('adliyeler.html','Adliyelere Göre Zabıt Kâtipliği Taban Kelime ve KPSS Puanları | Kâtip Klavye','%d adliye ve bölge adliye mahkemesi için zabıt kâtipliği klavye taban kelime sayıları ve KPSS taban puanları. Adliyenizi seçin.'%len(ADL),
 '<h1>Adliyelere göre zabıt kâtipliği taban kelime ve KPSS puanları</h1><p>Aşağıda %d adliye ve bölge adliye mahkemesinin sayfası var. Her sayfada o adliyenin son alımlardaki taban kelime sayısı, KPSS taban puanları, kontenjanı ve sınavda kullanılan klavye bilgisi yer alır. Hepsini tek tabloda karşılaştırmak için <a href="adliye-taban-puanlari.html">karşılaştırmalı tabloyu</a> kullanın.</p>%s<ul style="columns:2;padding-left:18px;line-height:1.9">%s</ul>'%(len(ADL),UYARI,_li))
ADL_URL.append('adliyeler.html')

# ---- il sayfaları
IL={}
for r in ADL: IL.setdefault(il_of(r['ad']),[]).append(r)
def _son(r):
    g=[z['kel'] for z in r['k25'] if z['tur']=='Genel' and z['kel']]
    return (r['k26'][0] if r['k26'] else None, g[0] if g else None, sum(z['kon'] or 0 for z in r['k25']) or None)
for il,L in sorted(IL.items(),key=lambda x:slug(x[0])):
    sat=''
    for r in L:
        a,b,c=_son(r)
        sat+='<tr><td><a href="%s">%s</a></td><td class="buyuk">%s</td><td>%s</td><td>%s</td></tr>'%(dosya_ad(r['ad']),html.escape(tamad(r['ad'])),('%d <small>kelime</small>'%a) if a else '—',('%d kelime'%b) if b else '—',('%d kişi'%c) if c else '—')
    g='<h1>%s zabıt kâtipliği taban kelime ve KPSS puanları</h1><p>%s ilinde elimizde verisi olan %d adliye var. Aşağıda her birinin son alımlardaki taban kelime sayısı yer alıyor; KPSS tabanları ve ayrıntı için adliyenin adına tıklayın. Taban kelime, o adliyeye yerleşen son adayın uygulamalı sınavda 3 dakikada yazdığı doğru kelime sayısıdır; baraj her yerde 90 kelimedir.</p><p><a class="btn" href="sinav-simulasyonu.html">Kaç kelime yazdığını ölç (3 dakika)</a></p><div style="overflow-x:auto"><table><tr><th>Adliye</th><th>2026 tabanı</th><th>2025 tabanı</th><th>2025 kontenjanı</th></tr>%s</table></div>%s<p class="soluk"><a href="adliyeler.html">Bütün adliyeler</a> · <a href="adliye-taban-puanlari.html">Karşılaştırmalı tablo</a> · <a href="zabit-katipligi-alimi-sartlar-ve-surec.html">Alım şartları ve süreç</a></p>'%(html.escape(il),html.escape(il),len(L),sat,UYARI)
    _ik=[I26[r['ad']] for r in L if r['ad'] in I26]
    if _ik:
        _r=''.join('<tr><td>%s</td><td>%s kişi</td><td class="buyuk">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'%tuple([html.escape(v[0]),v[1]]+[('—' if x=='TC' else x.replace('.',',')) for x in v[2:6]]) for v in _ik)
        g=g.replace('<p class="soluk"><a href="adliyeler.html">','<h2>2026 icra kâtipliği</h2><div style="overflow-x:auto"><table><tr><th>Komisyon</th><th>Kontenjan</th><th>Taban kelime</th><th>Lise P94</th><th>Önl. P93</th><th>Lisans P3</th></tr>'+_r+'</table></div><p><a href="2026-icra-katipligi-taban-puanlari.html">Bütün komisyonların 2026 icra kâtipliği tabanları</a></p><p class="soluk"><a href="adliyeler.html">',1)
    g=g.replace('<p class="soluk"><a href="adliyeler.html">',plan_kutu()+'<p class="soluk"><a href="adliyeler.html">',1)
    yasal(il_dosya(il),'%s Zabıt Kâtipliği Taban Kelime ve KPSS Puanları | Kâtip Klavye'%il,'%s ilindeki adliyelerde zabıt kâtipliği alımı kaç kelime ve kaç KPSS ile kapattı? %d adliyenin taban kelime sayıları tek sayfada.'%(il,len(L)),g); ADL_URL.append(il_dosya(il))
_ilL=''.join('<a href="%s">%s</a> · '%(il_dosya(il),html.escape(il)) for il in sorted(IL,key=slug))[:-3]

# ---- alım şartları ve süreç
yasal('zabit-katipligi-alimi-sartlar-ve-surec.html','Zabıt Kâtipliği Alımı: Şartlar, Aşamalar ve Klavye Sınavı Kuralları | Kâtip Klavye','Zabıt kâtipliği alımı nasıl işler? KPSS ile çağrı, 3 dakikalık klavye sınavı, sözlü sınav; 2025 yönetmelik değişikliğiyle gelen yeni kurallar.',
 '<h1>Zabıt kâtipliği alımı: şartlar, aşamalar ve klavye sınavı kuralları</h1><p>Bu sayfa alım sürecini özetler. Başvuru tarihleri, kontenjanlar ve o alıma özel şartlar her seferinde Adalet Bakanlığının ilanıyla duyurulur; <b>bağlayıcı olan ilandır</b>. Güncel duyurular için <a href="https://pgm.adalet.gov.tr" rel="noopener" target="_blank">Adalet Bakanlığı Personel Genel Müdürlüğü</a> sayfasına bakın.</p>'
 '<h2>Üç aşama</h2><ol><li><b>KPSS puanıyla başvuru ve çağrı.</b> Adaylar KPSS puanına göre sıralanır; uygulamalı sınava ilan edilen kadronun <b>10 katı</b> aday çağrılır (eskiden 20 katıydı).</li><li><b>Uygulamalı (klavye) sınavı.</b> Verilen metinden 3 dakikada en az 90 doğru kelime yazmak gerekir.</li><li><b>Sözlü sınav.</b> Uygulamalı sınavda başarılı olanlar sözlü sınava alınır.</li></ol>'
 '<h2>Klavye sınavında elenme nedenleri</h2><ul><li>3 dakikada 90 doğru kelimenin altında kalmak.</li><li>Yanlış kelimelerin, yazılan kelimelerin %25’ini geçmesi (eskiden sınır %40’tı).</li><li>22 ve üzeri kelime atlamak.</li></ul><p>Klavye düzenini (F ya da Q) başvuruda aday seçer.</p>'
 '<h2>2025 değişikliğiyle gelenler</h2><p>30 Mayıs 2025 tarihli Resmî Gazete’de yayımlanan yönetmelik değişikliğiyle:</p><ul><li>35 yaş üst sınırı kaldırıldı.</li><li>Bilgisayar sertifikası şartı kaldırıldı.</li><li>Hukuk ve adalet bölümü mezunlarına kontenjanın %50’sine kadar öncelik tanınabiliyor.</li><li>Klavye sınavında yanlış oranı sınırı %40’tan %25’e indi; uygulamalı sınava çağrılan aday sayısı kadronun 20 katından 10 katına düştü.</li></ul><p class="soluk">Bu özet bilgi amaçlıdır, resmî metnin yerini tutmaz. Kurallar alımdan alıma değişebilir; başvurduğunuz ilanı ve yönetmeliğin güncel hâlini okuyun.</p>'
 '<h2>Hazırlık</h2><p><a class="btn" href="sinav-simulasyonu.html">Sınav simülasyonunu başlat</a> <a class="btn gri" href="adliyeler.html">Adliye taban kelimeleri</a> <a class="btn gri" href="zabit-katipligi-sozlu-sinav-sorulari.html">Sözlü sınav soruları</a></p>')
ADL_URL.append('zabit-katipligi-alimi-sartlar-ve-surec.html')

# ---- sözlü sınav soruları
SOZLU=[('Yargı teşkilatı',[
 ('Adli yargıda ilk derece mahkemeleri hangileridir?','Hukuk mahkemeleri (sulh hukuk, asliye hukuk ve özel görevli hukuk mahkemeleri) ile ceza mahkemeleridir (asliye ceza, ağır ceza ve özel görevli ceza mahkemeleri).'),
 ('İstinaf nedir, hangi mahkeme bakar?','İlk derece mahkemesi kararının ikinci derecede incelenmesidir. Adli yargıda bölge adliye mahkemeleri, idari yargıda bölge idare mahkemeleri bakar.'),
 ('Temyiz mercii neresidir?','Adli yargıda Yargıtay, idari yargıda Danıştay.'),
 ('İdari yargının ilk derece mahkemeleri hangileridir?','İdare mahkemeleri ve vergi mahkemeleri.'),
 ('Anayasa Mahkemesi kaç üyeden oluşur?','15 üyeden.'),
 ('Hâkimler ve Savcılar Kurulu kaç üyelidir, başkanı kimdir?','13 üyelidir; başkanı Adalet Bakanıdır.'),
 ('Uyuşmazlık Mahkemesinin görevi nedir?','Adli ve idari yargı mercileri arasındaki görev ve hüküm uyuşmazlıklarını kesin olarak çözmek.'),
 ('Yüce Divan sıfatıyla hangi mahkeme yargılama yapar?','Anayasa Mahkemesi.'),
 ('Sayıştay ne iş yapar?','Kamu idarelerinin gelir, gider ve mallarını Türkiye Büyük Millet Meclisi adına denetler.')]),
 ('Kâtiplik ve kalem işleri',[
 ('Zabıt kâtibinin başlıca görevleri nelerdir?','Duruşma tutanağını yazmak, dosyaları düzenli tutmak, yazışmaları ve tebligat işlemlerini hazırlamak, işlemleri UYAP üzerinden yürütmek.'),
 ('UYAP neyin kısaltmasıdır?','Ulusal Yargı Ağı Bilişim Sistemi.'),
 ('Duruşma tutanağını kimler imzalar?','Hâkim (heyet hâlinde çalışan mahkemede başkan) ve zabıt kâtibi.'),
 ('Tebligat nedir?','Hukuki bir işlemin, ilgilisine kanuna uygun biçimde yazılı olarak bildirilmesidir.'),
 ('Müzekkere nedir?','Mahkemenin ya da savcılığın bir kurumdan bilgi, belge ya da işlem istemek için yazdığı resmî yazıdır.'),
 ('Tensip zaptı nedir?','Dava açıldıktan sonra duruşma gününün ve yapılacak ön işlemlerin belirlendiği tutanaktır.'),
 ('Celse ne demektir?','Duruşmanın her bir oturumudur.'),
 ('Keşif nedir?','Hâkimin uyuşmazlık konusunu yerinde ya da mahkemede bizzat inceleyerek bilgi edinmesidir.'),
 ('Bilirkişi kimdir?','Çözümü özel ya da teknik bilgi gerektiren konularda görüşüne başvurulan uzmandır.'),
 ('İstinabe (talimat) nedir?','Bir mahkemenin, kendi yargı çevresi dışındaki bir işlemin yapılmasını başka yerdeki mahkemeden istemesidir.'),
 ('Gerekçeli karar nedir?','Hükmün dayandığı olguların ve hukuki nedenlerin açıklandığı yazılı karardır.'),
 ('Kesinleşme şerhi nedir?','Kararın kesinleştiğini ve hangi tarihte kesinleştiğini gösteren, karara düşülen açıklamadır.'),
 ('İddianameyi kim düzenler?','Cumhuriyet savcısı düzenler; mahkemenin kabul etmesiyle kamu davası açılmış olur.'),
 ('Ceza davasında sanık, müşteki ve katılan kimdir?','Sanık hakkında dava açılan kişidir; müşteki şikâyetçidir; katılan, kamu davasına katılma talebi kabul edilen kişidir.')]),
 ('Anayasa ve genel kültür',[
 ('Yürürlükteki anayasa hangi yıl kabul edilmiştir?','1982.'),
 ('Türkiye Büyük Millet Meclisi kaç milletvekilinden oluşur?','600.'),
 ('Cumhurbaşkanının görev süresi kaç yıldır?','5 yıl. Bir kimse en fazla iki defa Cumhurbaşkanı seçilebilir.'),
 ('Seçme yaşı kaçtır?','18.'),
 ('Atatürk ilkeleri nelerdir?','Cumhuriyetçilik, milliyetçilik, halkçılık, devletçilik, laiklik ve inkılapçılık.'),
 ('İstiklal Marşı’nı kim yazmıştır, ne zaman kabul edilmiştir?','Mehmet Âkif Ersoy yazmıştır; 12 Mart 1921’de kabul edilmiştir.'),
 ('Türkiye Büyük Millet Meclisi ne zaman açılmıştır?','23 Nisan 1920.'),
 ('Cumhuriyet ne zaman ilan edilmiştir?','29 Ekim 1923.'),
 ('Devlet memurlarının tabi olduğu temel kanun hangisidir?','657 sayılı Devlet Memurları Kanunu.')]),
 ('Kişisel sorular',[
 ('Kendinizi tanıtır mısınız?','Kısa tutun: eğitim, varsa iş deneyimi, bu göreve uygun bir iki özellik. Ezber cümle yerine kendi cümlenizle, bir dakikayı geçmeden anlatın.'),
 ('Neden zabıt kâtibi olmak istiyorsunuz?','Görevin ne olduğunu bildiğinizi gösterin: duruşma tutanağı, dosya düzeni, süreli işler. Düzenli ve dikkatli çalışmaya yatkınlığınızı somut bir örnekle anlatın.'),
 ('Yoğun iş yükü altında nasıl çalışırsınız?','Öncelik sıralaması yaptığınızı, süreli işleri öne aldığınızı ve hatayı azaltmak için kontrol alışkanlığınızı anlatın.')])]
_sz=''.join('<h2>%s</h2>%s'%(b,''.join('<details style="margin:8px 0;padding:10px 14px;border:1px solid var(--cizgi);border-radius:10px"><summary style="cursor:pointer;font-weight:600">%s</summary><p style="margin:8px 0 0">%s</p></details>'%(q,a) for q,a in L)) for b,L in SOZLU)
yasal('zabit-katipligi-sozlu-sinav-sorulari.html','Zabıt Kâtipliği Sözlü Sınav Soruları ve Cevapları | Kâtip Klavye','Zabıt kâtipliği sözlü sınavına hazırlık: yargı teşkilatı, kalem terimleri, anayasa ve genel kültür soruları, kısa cevaplarıyla.',
 '<h1>Zabıt kâtipliği sözlü sınav soruları</h1><p>Sözlü sınavda sık sorulan konulardan %d soru. Soruya tıklayınca cevabı açılır; önce kendiniz cevaplayıp sonra kontrol edin.</p><p class="soluk">Bu sorular çalışma amaçlıdır; sınavda sorulacak soruların listesi değildir. Mevzuat değişebilir, güncel hâlini kontrol edin.</p>%s<p><a class="btn" href="sinav-simulasyonu.html">Klavye sınavına çalış</a> <a class="btn gri" href="zabit-katipligi-alimi-sartlar-ve-surec.html">Alım şartları ve süreç</a></p>'%(sum(len(L) for _,L in SOZLU),_sz))
ADL_URL.append('zabit-katipligi-sozlu-sinav-sorulari.html')

# ---- resmî değerlendirme kriterleri sayfası (kaynak: PGM ve CTE'nin yayımladığı kriter belgeleri)
_KR=[('Fazla vuruş','Bir harfi birden fazla yazmak','1 kelime hatası','mahkeme → mahkkeme'),
 ('Eksik vuruş','Bir harfi eksik yazmak','1 kelime hatası','mahkeme → mahkme'),
 ('Harf yer değiştirme','İki harfin yerini karıştırmak','1 kelime hatası','karar → karra'),
 ('Karakter hatası','Harf yerine noktalama işareti ya da rakam yazmak','1 kelime hatası','dava → dav4'),
 ('Kelime bölme','Kelimeyi araya boşluk koyarak parçalamak','Kelime doğru yazılmışsa 1 hata; yanlış yazılmışsa her parça ayrı 1 hata','verilmiştir → veril miştir (1 hata) · verl miştir (2 hata)'),
 ('Kelime birleştirme','İki kelimeyi arada boşluk bırakmadan yazmak','1 kelime hatası','karar verildi → kararverildi'),
 ('Fazla boşluk','Art arda birden fazla boşluk bırakmak','1 kelime hatası; kaç boşluk olursa olsun tek hata sayılır ve net kelime sayısından düşülür','karar␣␣verildi'),
 ('Karışık hata','Yukarıdakilerin dışında kalan hatalar; metne noktalama, rakam ya da metinde olmayan harf eklemek','1 kelime hatası','karar → karar.')]
_krT='<div style="overflow-x:auto"><table><thead><tr><th>Hata türü</th><th>Ne demek?</th><th>Nasıl sayılır?</th><th>Örnek</th></tr></thead><tbody>'+''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>'%tuple(html.escape(x) for x in r) for r in _KR)+'</tbody></table></div>'
_KRSSS=[('Atladığım kelime hata sayılır mı?','Hayır. Yazmadan geçtiğiniz kelime, kelime hatası sayılmaz. Ancak ayrı ayrı ya da peş peşe toplam 22 ve üzeri kelime atlarsanız, kaç kelime yazdığınıza bakılmadan sınav başarısız sayılır.'),
 ('Süre bittiğinde yarım kalan kelime hata mı?','Hayır. Süre dolduğunda yarım kalan son kelime “eksik son kelime” olarak işaretlenir ve hata sayılmaz.'),
 ('Yüzde 25 kuralı nedir?','Yanlış yazdığınız kelime sayısının toplam yazdığınız kelime sayısına oranı yüzde 25’i geçerse, yazdığınız metin anlam bütünlüğü şartını taşımıyor kabul edilir.'),
 ('Büyük harf ve noktalama kullanmalı mıyım?','Hayır. Ekrana gelen metin tamamen küçük harflidir; noktalama işareti ve paragraf içermez. Metne sadık kalmanız, noktalama, rakam ya da metinde olmayan bir ifade eklememeniz gerekir. Eklerseniz hata sayılır.'),
 ('Vuruş sayısı mı, kelime sayısı mı esas alınır?','Kelime bazlı sonuç esas alınır. Vuruş bazlı sonuç yalnızca bilgi amaçlı gösterilir.'),
 ('Metni komisyon mu seçiyor?','Hayır. Metinler programa önceden kaydedilmiştir ve sınav anında sistem tarafından otomatik seçilir. Komisyon metin seçemez, ekleyemez, değiştiremez; adaya basılı metin verilmez.'),
 ('Sınav sırasında program kapanırsa ne olur?','Elektrik ya da internet kesintisi gibi bir nedenle program kapanırsa sonuç kaydedilmez ve aday sonraki gruplardan birinde yeniden sınava alınabilir. Programı aday kendisi kapatırsa tutanak tutulur, sınav geçersiz sayılır ve aday yeniden sınava alınmaz.')]
_krS=''.join('<h3>%s</h3><p>%s</p>'%(html.escape(q),html.escape(a)) for q,a in _KRSSS)
yasal('klavye-sinavi-degerlendirme-kriterleri.html','Klavye Sınavında Hatalar Nasıl Sayılır? Resmî Değerlendirme Kriterleri | Kâtip Klavye','Zabıt kâtipliği klavye sınavında hangi hata kaç kelime hatası sayılır? Fazla vuruş, kelime bölme, atlanan kelime, yüzde 25 kuralı: Bakanlığın yayımladığı kriterlerin sade anlatımı.',
 '<h1>Klavye sınavında hatalar nasıl sayılır?</h1>'
 '<p>Zabıt kâtipliği uygulamalı sınavı, Adalet Bakanlığı Bilgi İşlem Genel Müdürlüğünün geliştirdiği Onparmak Klavye Programı ile yapılır ve <b>3 dakika (180 saniye)</b> sürer. Sonucunuz program tarafından otomatik hesaplanır. Aşağıdaki kurallar, Personel Genel Müdürlüğünün yayımladığı “Zabıt Kâtibi Uygulamalı Sınav Değerlendirme Kriterleri” belgesinin sade anlatımıdır.</p>'
 '<p><a class="btn" href="sinav-simulasyonu.html">Aynı kurallarla deneme yap (3 dakika)</a></p>'
 '<h2>Hangi hata kaç hata sayılır?</h2>'+_krT+
 '<p class="soluk">Örnekler kuralı göstermek için bu site tarafından yazılmıştır; belgede yer almaz.</p>'
 '<h2>Hata sayılmayanlar</h2><ul><li><b>Atlanan kelime:</b> yazılmayan kelime hata sayılmaz. Ancak toplam <b>22 ve üzeri</b> kelime atlanırsa sınav başarısız sayılır.</li><li><b>Eksik son kelime:</b> süre bittiğinde yarım kalan son kelime hata sayılmaz.</li></ul>'
 '<h2>Yüzde 25 kuralı</h2><p>Yanlış yazılan kelime sayısının toplam yazılan kelime sayısına oranı yüzde 25’ten fazlaysa metin anlam bütünlüğü şartını taşımıyor kabul edilir. Örneğin toplam 120 kelime yazdıysanız en çok 30 yanlış kelimeniz olabilir.</p>'
 '<h2>Baraj bu belgede yazmaz</h2><p>En az kaç doğru kelime yazmanız gerektiği değerlendirme kriterleri belgesinde yer almaz; o kural yönetmelikte ve alım ilanında bulunur. Yönetmeliğe göre zabıt kâtibi adayları üç dakikada en az doksan kelime yazmak zorundadır. Kontenjan az, başvuru çok olduğunda bir adliyeye yerleşmek için gereken kelime sayısı barajın üstüne çıkar: <a href="adliye-taban-puanlari.html">adliyelerin geçmiş taban kelime sayıları</a>.</p>'
 '<h2>Sık sorulanlar</h2>'+_krS+
 '<h2>İcra kâtipliği ve cezaevi kâtipliği</h2><p>Ceza İnfaz Kurumu Kâtibi (büro personeli) uygulamalı sınavı için Ceza ve Tevkifevleri Genel Müdürlüğünün yayımladığı kriter belgesi de aynı kuralları içerir: aynı program, 3 dakika, aynı hata türleri, 22 kelime ve yüzde 25 sınırları. İcra kâtipliği için başvurduğunuz ilanın ekindeki kriterleri okuyun.</p>'
 '<h2>Kaynak</h2><p><a href="https://pgm.adalet.gov.tr/Resimler/SayfaDokuman/5092025151355De%C4%9Ferlendirme%20Kriterleri.pdf" rel="noopener" target="_blank">Zabıt Kâtibi Uygulamalı Sınav Değerlendirme Kriterleri (pgm.adalet.gov.tr, PDF)</a><br><a href="https://cte.adalet.gov.tr/Resimler/SayfaDokuman/20260710102034958Ek%20-%201%20B%C3%BCro%20Personeli%20(Ceza%20%C4%B0nfaz%20Kurumu%20K%C3%A2tibi)%20Uygulamal%C4%B1%20S%C4%B1nav%20De%C4%9Ferlendirme%20Kriterleri.pdf" rel="noopener" target="_blank">Büro Personeli (Ceza İnfaz Kurumu Kâtibi) Uygulamalı Sınav Değerlendirme Kriterleri (cte.adalet.gov.tr, PDF)</a></p>'
 '<p class="soluk">Bu sayfa bilgi amaçlıdır. Kurallar değişebilir; başvurduğunuz alımın ilanını ve ekindeki güncel kriterleri esas alın.</p>')
ADL_URL.append('klavye-sinavi-degerlendirme-kriterleri.html')
_p=os.path.join(CIKTI,'adliyeler.html');_t=open(_p,encoding='utf-8').read().replace('<ul style="columns:2','<p><b>İllere göre:</b> '+_ilL+'</p><p><a href="zabit-katipligi-alimi-sartlar-ve-surec.html">Alım şartları ve süreç</a> · <a href="zabit-katipligi-sozlu-sinav-sorulari.html">Sözlü sınav soruları</a></p><ul style="columns:2',1);open(_p,'w',encoding='utf-8').write(_t)

# ---- 2026 icra kâtipliği taban sayfası

def _icra26():
    V=[l.split('|') for l in ICRA26_R.splitlines()]
    def h(x): return '<td class="soluk">—</td>' if x=='TC' else '<td>%s</td>'%x
    sat=''.join('<tr data-k="%s"><td><b>%s</b></td><td>%s</td>%s%s%s%s</tr>'%(v[2] if v[2]!='TC' else '',html.escape(v[0]),v[1],h(v[2]).replace('<td>','<td><b>').replace('</td>','</b></td>') if v[2]!='TC' else h(v[2]),h(v[3]),h(v[4]),h(v[5])) for v in V)
    g=('<h1>2026 icra kâtipliği taban kelime ve KPSS puanları</h1>'
     '<p>Adalet Bakanlığının 2026 yılında yaptığı 900 kişilik sözleşmeli icra kâtibi alımında 65 adalet komisyonunun kontenjanı, uygulamalı sınavda son yerleşen adayın 3 dakikada yazdığı doğru kelime sayısı ve lise (P94), ön lisans (P93), lisans (P3) KPSS taban puanları aşağıda. Başvuru için KPSS şartı 70 puandı.</p>'
     '<p>En yüksek kelime tabanı Nevşehir\'de 140, en düşük Batman ve Sivas\'ta 97 oldu. Kontenjanın 501\'i İstanbul\'daki beş komisyondaydı; orada KPSS tabanı 70\'e kadar indi, eleyen klavye oldu.</p>'
     '<h2>Kelimen kaç komisyona yeterdi?</h2><div class="satir"><label>3 dakikada yazdığın doğru kelime<input type="number" id="ikK" min="0" max="400" placeholder="örnek: 125"></label></div><p id="ikS" class="okuma">Kelime sayını yaz; 2026 tabanlarıyla karşılaştıralım. Bilmiyorsan önce <a href="sinav-simulasyonu.html">3 dakikalık sınav denemesi</a> yap.</p>'
     '<div class="satir"><label>Komisyon ara<input type="search" id="ikA" placeholder="örnek: Bursa"></label></div>'
     '<div style="overflow-x:auto"><table id="ikT"><tr><th>Komisyon</th><th>Kontenjan</th><th>Taban kelime</th><th>Lise P94</th><th>Ön lisans P93</th><th>Lisans P3</th></tr>'+sat+'</table></div>'
     '<p class="soluk">— : komisyon bu veriyi paylaşmadı.</p>'+plan_kutu(0,'İcra kâtipliği klavyesi sanıldığı kadar zor değil')+UYARI+
     '<p><a class="btn" href="sinav-simulasyonu.html">Ücretsiz sınav denemesi yap</a> <a class="btn gri" href="adliye-taban-puanlari.html">Zabıt kâtipliği tabanları</a></p>'
     '<script>(function(){var T=document.getElementById("ikT"),R=[].slice.call(T.rows,1);document.getElementById("ikA").addEventListener("input",function(){var q=this.value.toLocaleLowerCase("tr");R.forEach(function(r){r.style.display=r.cells[0].textContent.toLocaleLowerCase("tr").indexOf(q)<0?"none":"";});});'
     'document.getElementById("ikK").addEventListener("input",function(){var n=Number(this.value)||0,s=document.getElementById("ikS"),y=[],t=0;R.forEach(function(r){var k=Number(r.getAttribute("data-k"));if(!k)return;t++;r.style.background="";if(n&&n>=k){y.push(r.cells[0].textContent);r.style.background="rgba(21,122,60,.13)";}});if(!n){s.textContent="Kelime sayını yaz.";return;}'
     's.innerHTML="<b>"+t+" komisyonun "+y.length+" tanesinde</b> tabanı geçiyordun"+(y.length?" (yeşil satırlar).":". En düşük taban 97 kelimeydi; <a href=\\"sinav-simulasyonu.html\\">sınav denemesiyle</a> çalış.");});})();</script>')
    yasal('2026-icra-katipligi-taban-puanlari.html','2026 İcra Kâtipliği Taban Kelime ve KPSS Puanları (65 Komisyon) | Kâtip Klavye','2026 icra kâtipliği alımında 65 adalet komisyonunun kontenjanı, taban kelime sayısı ve P94, P93, P3 KPSS taban puanları. Kelimeni yaz, kaç komisyona yettiğini gör.',g)
    ADL_URL.append('2026-icra-katipligi-taban-puanlari.html')
_icra26()
# ---- memur maaşı sayfası (maas.katipklavyesi.com gömülü)
MAAS_GOVDE=('<h1>Memur maaşın ne eder?</h1><p>Maaşını yaz; kaç gram altın, kaç dolar ettiğini, Ocak\'tan beri enflasyon karşısında ne kadar eridiğini ve 2027 zammının neyi karşılayacağını gör. '
 'Hazır düğmelerde en düşük memur maaşı (aile yardımı dahil, Temmuz 2026: 70.224 TL), en düşük emekli aylığı ve asgari ücret var; kendi maaşını da yazabilirsin. Yazdığın rakam yalnızca kendi tarayıcında kalır.</p>'
 '<p><a class="btn" href="https://maas.katipklavyesi.com/?yukle=1" target="_blank" rel="noopener">Uygulamayı telefona indir</a> <a class="btn gri" href="https://maas.katipklavyesi.com/" target="_blank" rel="noopener">Tam ekran aç</a></p>'
 '<p class="soluk">Asgari ücret: Çalışma ve Sosyal Güvenlik Bakanlığı · Enflasyon: TÜİK · Altın ve dolar: piyasa ortalamaları. Sonuçlar yaklaşıktır.</p>')
MAAS_CER=('<iframe id="maasCerceve" title="Maaşın Ne Eder hesaplayıcısı" style="width:100%;height:1400px;border:0;border-radius:14px;display:block;margin-top:16px;background:transparent"></iframe>'
 "<script>(function(){var c=document.getElementById('maasCerceve'),son='';function yukle(){var t=document.body.classList.contains('koyu')?'koyu':'acik';if(t===son)return;son=t;c.src='https://maas.katipklavyesi.com/?gom=1&tema='+t;}yukle();if(window.MutationObserver)new MutationObserver(yukle).observe(document.body,{attributes:true,attributeFilter:['class']});"
 "window.addEventListener('message',function(e){if(e.origin!=='https://maas.katipklavyesi.com'||!e.data||typeof e.data.mneH!=='number')return;c.style.height=Math.max(600,Math.min(20000,e.data.mneH))+'px';});})();</script>")
open(os.path.join(CIKTI,DOSYA['maas']),'w',encoding='utf-8').write(kafa('Memur Maaşı Kaç Gram Altın, Kaç Dolar? 2026 Maaş Hesaplama | Kâtip Klavye','Memur maaşın kaç gram altın, kaç dolar ediyor? Ocak\'tan beri enflasyonla ne kadar eridi, 2027 zammı neyi karşılar? En düşük memur maaşıyla hemen hesapla.',DOSYA['maas'])+'<body>\n@@TS@@%s\n<main><div class="kart">%s</div>%s</main>\n<footer>%s%s</footer>\n@@TY@@%s\n</body>\n</html>\n'%(nav_yap('maas'),MAAS_GOVDE,MAAS_CER,footer0,YASAL,KUCUK))
ADL_URL.append(DOSYA['maas'])
open(CIKTI+'/robots.txt','w').write('User-agent: *\nAllow: /\n'+('Sitemap: %s/sitemap.xml\n'%SITE_URL if SITE_URL else ''))
if SITE_URL:
    urls=[d for d,_,_,_,_,_,_,i in S if i]+['hakkinda-ve-iletisim.html','gizlilik-ve-cerez.html','kullanim-sartlari.html']+ADL_URL
    open(CIKTI+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>%s/%s</loc><lastmod>%s</lastmod></url>\n'%(SITE_URL,'' if d=='index.html' else d[:-5] if d.endswith('.html') else d,BUGUN) for d in urls)+'</urlset>\n')
print(len(os.listdir(CIKTI)),'dosya'); 
for f in sorted(os.listdir(CIKTI)): print('  %7d %s'%(os.path.getsize(os.path.join(CIKTI,f)),f))

import glob
for _f in glob.glob(os.path.join(CIKTI,'*.html')):
    _t=open(_f,encoding='utf-8').read()
    if '@@TS@@' in _t or '@@TY@@' in _t:
        open(_f,'w',encoding='utf-8').write(_t.replace('@@TS@@',TEMAS+'\n').replace('@@TY@@',TEMAY))

# ---- reklam alanlari + mobil alt cubuk
# AdSense onayi gelince: REKLAM_ID='ca-pub-...' yaz. Reklam birimi kimlikleri (AdSense > Reklamlar > Reklam birimi) REKLAM_SLOT'a girilir.
# Kimlik bos oldugu surece alanlar gizlidir; yerlesimi gormek icin adresin sonuna ?reklam=1 eklenir.
REKLAM_ID='ca-pub-3022411226010684'
REKLAM_SLOT={'ust':'','ic':'','sonuc':'','alt':'','yan':''}
_RKB={'ust':'728×90 / mobil 320×100','ic':'içerik arası 336×280','sonuc':'sonuç altı 336×280','alt':'sayfa sonu 728×90','yan':'yan sütun 300×600'}
def rk(tip):
    if REKLAM_ID and REKLAM_SLOT.get(tip):
        ic='<small>Reklam</small><ins class="adsbygoogle" style="display:block;width:100%%" data-ad-client="%s" data-ad-slot="%s" data-ad-format="%s" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({});</script>'%(REKLAM_ID,REKLAM_SLOT[tip],'vertical' if tip=='yan' else 'auto')
        return '<div class="rk rk-%s rkDolu">%s</div>'%(tip,ic)
    return '<div class="rk rk-%s" aria-hidden="true"><i>Reklam alanı · %s</i></div>'%(tip,_RKB[tip])
RK_CSS="""
.rk{display:none}
body.rkOn .rk,.rk.rkDolu{display:flex;flex-direction:column;align-items:center;justify-content:center;margin:0 0 16px;overflow:hidden;color:var(--soluk);font-size:12px;text-align:center}
.rk small{display:block;font-size:10px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:4px;opacity:.7}
body.rkOn .rk:not(.rkDolu){border:1px dashed var(--ana2);border-radius:12px;background:var(--kutu)}
.rk-ust,.rk-alt{min-height:96px}.rk-ic,.rk-sonuc{min-height:260px}
.rk-alt{margin-top:8px!important}
body.rkOn .rk-yan,.rk-yan.rkDolu{display:none}
@media(min-width:1460px){body:not([data-site]).rkOn .rk-yan,body:not([data-site]) .rk-yan.rkDolu{display:flex;position:fixed;top:26px;right:18px;width:300px;min-height:600px;margin:0}}
@media(min-width:1460px){body:not([data-site]).rkOn main,body:not([data-site]):has(.rk-yan.rkDolu) main{max-width:calc(100vw - 248px - 336px)}}
@media(min-width:1780px){body[data-site].rkOn .rk-yan,body[data-site] .rk-yan.rkDolu{display:flex;position:fixed;top:26px;right:18px;width:300px;min-height:600px;margin:0}}
body.sinavmod .rk,body.dlYaz .rk,section[hidden] .rk{display:none!important}
@media print{.rk,.altBar{display:none!important}}
.altBar{display:none}
@media(max-width:959px){
.altBar{position:fixed;left:0;right:0;bottom:0;z-index:55;display:grid;grid-template-columns:repeat(5,1fr);background:var(--ana);border-top:1px solid rgba(255,255,255,.14);padding-bottom:env(safe-area-inset-bottom);box-shadow:0 -4px 14px rgba(0,0,0,.25)}
.altBar a,.altBar button{display:flex;flex-direction:column;align-items:center;gap:3px;padding:8px 2px 7px;color:#c9d8ec;font-weight:600;font-size:11px;line-height:1.1;font-family:inherit;text-decoration:none;background:none;border:0;cursor:pointer}
.altBar svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.altBar .on{color:#ffd24a}
body{padding-bottom:60px}
body.sinavmod{padding-bottom:0}
body.sinavmod .altBar,body.dokun .altBar,body:has(textarea:focus) .altBar,body:has(input:focus) .altBar{display:none}
}
"""
open(CIKTI+'/app.css','a',encoding='utf-8').write(RK_CSS)
_AB=[('index.html','Ana Sayfa','M3 11l9-8 9 8M5 10v10h14V10'),('sinav-simulasyonu.html','Sınav','M12 8v5l3 2M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM9 2h6'),('klavye-hiz-testi.html','Hız Testi','M4 18a9 9 0 1 1 16 0M12 14l4-5'),('adliye-taban-puanlari.html','Tabanlar','M3 21h18M5 21V10M9 21V10M15 21V10M19 21V10M2 10l10-6 10 6z')]
def alt_bar(dosya):
    x=''.join('<a href="%s"%s><svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>%s</a>'%(h,' class="on" aria-current="page"' if h==dosya else '',d,t) for h,t,d in _AB)
    return '<div class="altBar" role="navigation" aria-label="Hızlı menü">%s<button type="button" onclick="window.scrollTo(0,0);var n=document.querySelector(\'nav\');if(n&&!n.classList.contains(\'acik\'))document.getElementById(\'menuAc\').click();"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>Menü</button></div>'%x
RK_JS="<script>if(/[?&]reklam=1/.test(location.search))document.body.classList.add('rkOn');</script>"
RK_KAFA='<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>\n'%REKLAM_ID if REKLAM_ID else ''
for _f in glob.glob(os.path.join(CIKTI,'*.html')):
    _t=open(_f,encoding='utf-8').read(); _d=os.path.basename(_f)
    if '<main>' not in _t or '</main>' not in _t: continue
    _t=_t.replace('<main>','<main>'+rk('ust'),1)
    _i=_t.rindex('</main>'); _t=_t[:_i]+rk('alt')+_t[_i:]
    _t=_t.replace('<div class="bolum">Çalışmalar</div>',rk('ic')+'<div class="bolum">Çalışmalar</div>',1)
    _t=_t.replace('<div class="kart" id="sInceleme" hidden>',rk('sonuc')+'<div class="kart" id="sInceleme" hidden>',1)
    if 'data-site="1"' not in _t and _d!='404.html':
        _h=[m.start() for m in re.finditer(r'<h2',_t)]
        if len(_h)>=3: _k=_h[2] if len(_h)<8 else _h[len(_h)//2]; _t=_t[:_k]+rk('ic')+_t[_k:]
    _i=_t.rindex('</body>'); _t=_t[:_i]+rk('yan')+alt_bar(_d)+RK_JS+'\n'+_t[_i:]
    _ld=[]
    if _d=='index.html': _ld+=[{'@context':'https://schema.org','@type':'WebSite','name':'Kâtip Klavye','url':SITE_URL+'/','inLanguage':'tr'},{'@context':'https://schema.org','@type':'Organization','name':'Kâtip Klavye','url':SITE_URL+'/','sameAs':['https://www.instagram.com/katipklavyesi/']}]
    _h1=re.search(r'<h1[^>]*>(.*?)</h1>',_t,re.S); _ad=re.sub(r'<[^>]+>','',_h1.group(1)).strip() if _h1 else ''
    def _kirinti(*yol): return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':SITE_URL+'/'+u} for i,(n,u) in enumerate(yol)]}
    _u=_d[:-5]
    if _d.endswith('-taban-puani.html') or _d.endswith('-taban-puanlari.html'): _ld.append(_kirinti(('Ana Sayfa',''),('Adliye ve il tabanları','adliyeler'),(_ad,_u)))
    elif _d in ('zabit-katipligi-alimi-sartlar-ve-surec.html','zabit-katipligi-sozlu-sinav-sorulari.html','klavye-sinavi-degerlendirme-kriterleri.html','adliyeler.html'): _ld.append(_kirinti(('Ana Sayfa',''),(_ad,_u)))
    if _d=='klavye-sinavi-degerlendirme-kriterleri.html': _ld.append({'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in _KRSSS]})
    if _ld and SITE_URL: _t=_t.replace('</head>',''.join('<script type="application/ld+json">%s</script>\n'%json.dumps(x,ensure_ascii=False).replace('</','<\\/') for x in _ld)+'</head>',1)
    if RK_KAFA: _t=_t.replace('</head>',RK_KAFA+'</head>',1)
    open(_f,'w',encoding='utf-8').write(_t)
if REKLAM_ID: open(CIKTI+'/ads.txt','w').write('google.com, %s, DIRECT, f08c47fec0942fa0\n'%REKLAM_ID.replace('ca-',''))

# onbellek kirici: js/css adreslerine icerik ozeti ekle
import hashlib
def _oz(ad): return hashlib.md5(open(os.path.join(CIKTI,ad),'rb').read()).hexdigest()[:8]
_v={a:_oz(a) for a in ('app.js','app.css','veri-metinler.js')}
for _f in glob.glob(os.path.join(CIKTI,'*.html')):
    _t=open(_f,encoding='utf-8').read()
    for a,h in _v.items(): _t=_t.replace('"%s"'%a,'"%s?v=%s"'%(a,h))
    open(_f,'w',encoding='utf-8').write(_t)

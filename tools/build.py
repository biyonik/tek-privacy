"""Sayfaları üretir: python tools/build.py

Metinler burada, görünüm assets/site.css içinde. Çıktılar depoya eklenir;
GitHub Pages derleme yapmadan dosyaları olduğu gibi yayınlar.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://biyonik.github.io/tek-privacy/'
ISSUES = 'https://github.com/biyonik/tek-privacy/issues'
UPDATED = {'tr': '24 Aralık 2026', 'en': '24 December 2026'}

KINDS = [(1, '#ffdf9a'), (4, '#ffd3cd'), (3, '#ffcbc6'), (8, '#dccfff'), (9, '#cdeffa')]
BIG = {4, 5, 9, 10}

TR = dict(
    lang='tr', other='en', other_name='English', base='', other_href='en/', privacy='privacy/',
    title='TEK: Zincirleme Bulmaca', desc='Tek bir hamlen var. Doğru bloğu seç, bir yöne kaydır, zinciri izle. 10 dünya, 200 seviye ve her gün yeni bir tahta.',
    skip='İçeriğe geç', nav=[('#bloklar', 'Bloklar'), ('#dunyalar', 'Dünyalar'), ('#modlar', 'Modlar')], nav_privacy='Gizlilik',
    ids=('bloklar', 'dunyalar', 'modlar'),
    h1='Tek hamlen var. İyi seç.', lead='Bir bloğu komşusuna doğru kaydır, zincir başlasın. Dominolar devrilir, oklar uçar, bombalar patlar. Buradaki tahta oyunun gerçek kurallarıyla çalışır, hemen dene.',
    badge='Yakında Google Play’de',
    board=dict(tip='Bir bloğu tut, bir yöne kaydır', swipe='Şimdi bir komşusuna doğru kaydır', ice='Buz zinciri başlatamaz', perfect='Tertemiz!', one='Tek bir blok!', many='{n} blok ayakta kaldı', cell='{b}, {r}. satır, {c}. sütun',
               names={'D': 'Domino', 'B': 'Bomba', 'R': 'Döner', 'I': 'Buz', 'i': 'Çatlak buz', '>': 'Sağ ok', '<': 'Sol ok', '^': 'Yukarı ok', 'v': 'Aşağı ok'}),
    board_label='Oynanabilir tahta. Bloğu seçip ok tuşlarıyla da oynayabilirsin.', again='Tekrar dene', next='Sonraki tahta',
    kinds_h='Beş blok, beş huy', kinds_p='Hepsini bir dakikada öğrenirsin. Zor olan, hangisinin zinciri sonuna kadar taşıyacağını görmek.',
    kinds=[('Domino', 'İttiğin yöne devrilir, arkasındakine çarpar.'), ('Ok', 'Kim vurursa vursun hep kendi yönüne uçar.'), ('Bomba', 'Kısa bir an bekler, çevresindeki sekiz kareyi patlatır.'), ('Döner', 'Gelen vuruşu çeyrek tur çevirip yollar.'), ('Buz', 'İki vuruşta kırılır. Zinciri o başlatamaz.')],
    worlds_h='On dünya, iki yüz seviye', worlds_p='Yol ahşap bir masada başlar, taç salonunda biter. Son iki dünyada her tahtanın tek bir kusursuz hamlesi vardır.',
    worlds=[('Ahşap masa', 'Domino ve ilk köşeler'), ('Atölye', 'Oklar geliyor'), ('Maden', 'Bombalar geliyor'), ('Saat kulesi', 'Dönerler geliyor'), ('Kutup', 'Buz geliyor'), ('Gece pazarı', 'Hepsi bir arada'), ('Tren garı', 'Uzun zincirler'), ('Kütüphane', 'Tek blok bırakan tuzaklar'), ('Rasathane', 'Tek kusursuz hamle'), ('Taç salonu', 'Son sınav')],
    modes_h='Bugün nasıl oynamak istersin?',
    modes=[('Günün tahtası', 'Her gün herkes aynı tahtayı oynar ve yalnız bir hamlesi vardır. Sonucunu tahtayı ele vermeden paylaş.'), ('Kampanya', 'Dünyaları sırayla aç, istediğin seviyeye geri dön, yıldızlarını tamamla.'), ('Zincir Ustası', 'Sekiz tur, üç şans. Her turdan sonra seçtiğin kural oyunu değiştirir ve kurallar üst üste biner.'), ('Pratik', 'Süre yok, can yok. Zorluğu seç, istediğin kadar tahta çöz.')],
    shots=[('home', 'Oyunun ana ekranı'), ('world', 'Saat kulesi dünyasının seviyeleri'), ('result', 'Tek hamlede temizlenen tahtanın sonucu')],
    name_h='Bu damgayı kazanmak kolay değil', name_p='Tahtayı tek hamlede tertemiz bitirirsen seviyene oyunun adı basılır. Bir blok bile kaldıysa damga yok, ama tekrar denemek serbest.',
    calm_h='Rahat oyna',
    calm=[('11 dil', 'Türkçe, İngilizce, Almanca, İspanyolca, Fransızca, Portekizce, Lehçe, Rusça, Arapça, Japonca ve Korece.'), ('Hesap yok', 'Kayıt ya da giriş istemez. Aç ve oyna.'), ('İnternet gerekmez', 'Bütün bulmacalar uçak modunda da çalışır.'), ('Şekilden tanı', 'Bloklar yalnız renkle değil biçimle de ayrılır, renk körlüğünde de okunur.'), ('Sakin hareket', 'Telefonunda hareketi azalttıysan oyun da sakinleşir.'), ('Açık ve koyu', 'Tema telefonunun ayarına uyar, istersen kendin seçersin.')],
    ads_h='Reklam konusunda açık konuşalım',
    ads=[(1, 'Menülerin altında küçük bir reklam durur.'), (1, 'Seviye aralarında kısa reklamlar çıkar.'), (0, 'Zincir sürerken hiçbir zaman reklam çıkmaz.'), (0, 'Ödüllü reklam yalnız sen istersen oynar.'), (0, 'Tek seferlik satın alma, menüdeki ve seviye arasındaki reklamları kaldırır.')],
    priv_h='Oyun verin sende kalır',
    priv=['İlerlemen ve istatistiklerin yalnız cihazında durur. Bize ait bir sunucu yok.', 'Reklamları Google sunar ve bunun için bazı cihaz verilerini işler.', 'Bu sitede çerez ve izleyici yok.'],
    priv_link='Gizlilik politikasının tamamını oku', contact='İletişim', licence='Yazı tipi: Baloo 2, SIL Open Font License.', home='Ana sayfa',
    note='Ekran görüntüleri ve dünya resimleri oyunun kendi çizimleridir. Google Play, Google LLC’nin ticari markasıdır.',
)
EN = dict(
    lang='en', other='tr', other_name='Türkçe', base='../', other_href='../', privacy='../privacy/#en',
    title='TEK: Chain Reaction Puzzle', desc='You get a single move. Pick the right block, swipe it and watch the chain. 10 worlds, 200 levels and a new board every day.',
    skip='Skip to content', nav=[('#blocks', 'Blocks'), ('#worlds', 'Worlds'), ('#modes', 'Modes')], nav_privacy='Privacy',
    ids=('blocks', 'worlds', 'modes'),
    h1='You get one move. Pick well.', lead='Swipe a block into its neighbour and the chain begins. Dominoes fall, arrows fly, bombs go off. This board runs on the real rules of the game, so go ahead and try it.',
    badge='Coming soon to Google Play',
    board=dict(tip='Hold a block and swipe', swipe='Now swipe it toward a neighbour', ice='Ice cannot start a chain', perfect='Spotless!', one='One single block!', many='{n} blocks still standing', cell='{b}, row {r}, column {c}',
               names={'D': 'Domino', 'B': 'Bomb', 'R': 'Rotator', 'I': 'Ice', 'i': 'Cracked ice', '>': 'Right arrow', '<': 'Left arrow', '^': 'Up arrow', 'v': 'Down arrow'}),
    board_label='Playable board. You can also focus a block and use the arrow keys.', again='Try again', next='Next board',
    kinds_h='Five blocks, five habits', kinds_p='You learn them all in a minute. The hard part is seeing which one carries the chain to the end.',
    kinds=[('Domino', 'Falls the way you push it and knocks the next one.'), ('Arrow', 'Always flies its own way, no matter who hits it.'), ('Bomb', 'Waits a beat, then blasts the eight squares around it.'), ('Rotator', 'Turns the hit a quarter turn and passes it on.'), ('Ice', 'Breaks after two hits. It cannot start a chain.')],
    worlds_h='Ten worlds, two hundred levels', worlds_p='The road starts on a wooden table and ends in the crown hall. In the last two worlds every board has exactly one perfect move.',
    worlds=[('Wooden table', 'Dominoes and first corners'), ('Workshop', 'Arrows arrive'), ('Mine', 'Bombs arrive'), ('Clock tower', 'Rotators arrive'), ('Polar ice', 'Ice arrives'), ('Night market', 'Everything together'), ('Train station', 'Long chains'), ('Library', 'Traps that leave one block'), ('Observatory', 'One perfect move'), ('Crown hall', 'The final exam')],
    modes_h='How do you want to play today?',
    modes=[('Today’s board', 'Everyone plays the same board each day, with a single move. Share your result without giving the board away.'), ('Campaign', 'Open the worlds in order, return to any level and collect your missing stars.'), ('Chain Master', 'Eight rounds, three chances. The rule you pick after each round changes the game, and the rules add up.'), ('Practice', 'No timer, no lives. Choose a difficulty and solve as many boards as you like.')],
    shots=[('home', 'The home screen of the game'), ('world', 'Levels of the clock tower world'), ('result', 'Result of a board cleared in one move')],
    name_h='This stamp is not easy to earn', name_p='Clear a board in a single move and the name of the game is stamped on the level. TEK is Turkish for “one”. If even one block is left there is no stamp, but you can always try again.',
    calm_h='Play your way',
    calm=[('11 languages', 'English, Turkish, German, Spanish, French, Portuguese, Polish, Russian, Arabic, Japanese and Korean.'), ('No account', 'No sign-up and no login. Open it and play.'), ('No internet needed', 'Every puzzle works in flight mode too.'), ('Read by shape', 'Blocks differ by shape as well as colour, so they stay readable with colour blindness.'), ('Calm motion', 'If your phone reduces motion, the game calms down too.'), ('Light and dark', 'The theme follows your phone, or you can choose it yourself.')],
    ads_h='Let’s be clear about ads',
    ads=[(1, 'The menus show a small banner.'), (1, 'Short ads appear between levels.'), (0, 'No ad ever appears during a chain.'), (0, 'Rewarded ads play only when you ask for them.'), (0, 'A one-time purchase removes the banner and the ads between levels.')],
    priv_h='Your game data stays with you',
    priv=['Your progress and statistics are kept only on your device. We run no server.', 'Google serves the ads and processes some device data to do so.', 'This site has no cookies and no trackers.'],
    priv_link='Read the full privacy policy', contact='Contact', licence='Typeface: Baloo 2, SIL Open Font License.', home='Home',
    note='Screenshots and world pictures are the game’s own art. Google Play is a trademark of Google LLC.',
)

STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1.8l3 6.6 7.2.8-5.4 4.8 1.5 7.1L12 17.500l-6.300 3.600 1.500-7.100L1.800 9.200 9 8.400z"/></svg>'
AD = '<svg viewBox="0 0 28 28" aria-hidden="true"><rect x="2" y="5" width="24" height="18" rx="5" fill="#ffc43d"/><path d="M11.500 10v8l7-4z" fill="#1a2e33"/></svg>'
NO = '<svg viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="12" fill="#5bd6a0"/><path d="M8.500 14.500l4 4 7.500-8.500" fill="none" stroke="#1a2e33" stroke-width="3.200" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="3" fill="#1a2e33"/><rect x="8" y="5" width="8" height="12" rx="1" fill="#ffc43d"/></svg>'


def head(t, base, title, desc, path, alt):
    links = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alt)
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#16343a">
<link rel="canonical" href="{SITE}{path}">{links}
<link rel="icon" href="{base}assets/favicon.png"><link rel="apple-touch-icon" href="{base}assets/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}assets/og.jpg"><meta property="og:image:width" content="1024"><meta property="og:image:height" content="500">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{base}assets/fonts/baloo2-extrabold.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{base}assets/site.css">
</head>
'''


def logo(href):
    return f'<a class="logo" href="{href}" aria-label="TEK"><b>T</b><b>E</b><b>K</b></a>'


def home(t):
    b, a = t['base'], t['base'] + 'assets/'
    path = '' if t['lang'] == 'tr' else 'en/'
    nav = ''.join(f'<a class="sec" href="{h}">{n}</a>' for h, n in t['nav'])
    kinds = ''.join(f'<li><div class="pic" style="background:{c}"><span style="background-position:{s * 10}% 0"></span></div><h3>{n}</h3><p>{p}</p></li>' for (s, c), (n, p) in zip(KINDS, t['kinds']))
    worlds = ''.join(f'<li{" class=big" if i in BIG else ""}><img src="{a}worlds/{i:02}.webp" width="1120" height="600" loading="lazy" alt=""><div><b>{i}. {n}</b><small>{d}</small></div></li>' for i, (n, d) in enumerate(t['worlds'], 1))
    modes = ''.join(f'<div><dt>{n}</dt><dd>{d}</dd></div>' for n, d in t['modes'])
    shots = ''.join(f'<img src="{a}screens/{t["lang"]}-{f}.webp" width="560" height="996" loading="lazy" alt="{alt}">' for f, alt in t['shots'])
    calm = ''.join(f'<div><h3>{n}</h3><p>{p}</p></div>' for n, p in t['calm'])
    ads = ''.join(f'<li>{AD if k else NO}<span>{s}</span></li>' for k, s in t['ads'])
    priv = ''.join(f'<li>{NO if i != 1 else AD}<span>{s}</span></li>' for i, s in enumerate(t['priv']))
    row = ''.join(f'<span style="background-position:{s * 10}% 0"></span>' for s in (0, 2, 1, 4, 3))
    text = escape(json.dumps(t['board'], ensure_ascii=False))
    return head(t, b, t['title'], t['desc'], path, [('tr', ''), ('en', 'en/'), ('x-default', 'en/')]) + f'''<body>
<a class="skip" href="#main">{t['skip']}</a>
<div class="hero">
<header class="wrap top">{logo('./')}{nav}<a href="{t['privacy']}">{t['nav_privacy']}</a><a href="{t['other_href']}" lang="{t['other']}" hreflang="{t['other']}">{t['other_name']}</a></header>
<div class="wrap split" id="main">
<div class="copy"><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p><p class="badge">{PHONE}{t['badge']}</p><div class="row" aria-hidden="true">{row}</div></div>
<section class="game" aria-label="{t['board_label']}" data-text="{text}">
<div class="hud"><strong>0</strong><span role="status"></span></div>
<div class="stage"><div class="grid"></div>
<div class="end" hidden role="status"><div class="stars">{STAR * 3}</div><b class="stamp" hidden>TEK</b><p></p><div class="btns"><button class="b again" type="button">{t['again']}</button><button class="b go" type="button">{t['next']}</button></div></div>
</div></section>
</div></div>
<main>
<section class="cream band" id="{t['ids'][0]}"><div class="wrap"><div class="head"><h2>{t['kinds_h']}</h2><p class="lead">{t['kinds_p']}</p></div><ul class="kinds">{kinds}</ul></div></section>
<section class="band" id="{t['ids'][1]}"><div class="wrap head"><h2>{t['worlds_h']}</h2><p class="lead">{t['worlds_p']}</p></div><ol class="worlds">{worlds}</ol></section>
<section class="sun band" id="{t['ids'][2]}"><div class="wrap modes"><div><h2>{t['modes_h']}</h2><dl>{modes}</dl></div><div class="phones">{shots}</div></div></section>
<section class="name band"><div class="wrap"><b class="stamp" aria-hidden="true">TEK</b><div><h2>{t['name_h']}</h2><p class="lead">{t['name_p']}</p></div></div></section>
<section class="cream band"><div class="wrap"><div class="head"><h2>{t['calm_h']}</h2></div><div class="calm">{calm}</div></div></section>
<section class="band"><div class="wrap trust"><div><h2>{t['ads_h']}</h2><ul>{ads}</ul></div><div><h2>{t['priv_h']}</h2><ul>{priv}</ul><a class="link" href="{t['privacy']}">{t['priv_link']}</a></div></div></section>
</main>
<footer><div class="wrap">{logo('./')}<a href="{t['privacy']}">{t['nav_privacy']}</a><a href="{ISSUES}">{t['contact']}</a><a href="{t['other_href']}" lang="{t['other']}">{t['other_name']}</a><p>{t['note']} {t['licence']}</p></div></footer>
<script src="{a}boards.js"></script><script src="{a}board.js"></script>
</body>
</html>
'''


POLICY = dict(
    tr=dict(
        id='tr', h='Gizlilik politikası', meta=f'Yürürlük tarihi: {UPDATED["tr"]}. Uygulama: TEK (com.ahmetaltun.tek). Geliştirici: GitHub’da biyonik.',
        sums=[('Cihazında kalır', 'İlerlemen, ayarların, günlük sonuçların ve istatistiklerin.'), ('Google işler', 'Reklam göstermek için bazı cihaz verileri ve satın alma ödemesi.'), ('Bize gelmez', 'Hesabımız ve sunucumuz yok, oyun verini görmeyiz.')],
        body=f'''<p>TEK hesap istemez ve oyun verini bize göndermez. Uygulamada reklam vardır ve reklamları sunan Google bazı cihaz verilerini işler.</p>
<h3>Cihazında kalan veriler</h3><p>Ayarlar, kampanya ilerlemesi, günlük sonuçlar, istatistikler ve satın alma durumunun önbelleği cihazında saklanır. Bize ait bir sunucu yoktur. Android’in kendi yedekleme özelliği açıksa bu veriler senin Google hesabındaki yedeğe girebilir. Bu yedeğe erişimimiz yoktur.</p>
<h3>Reklamlar</h3><p>Reklamlar Google Mobile Ads SDK (AdMob) ile gösterilir. Google’ın açıklamasına göre bu SDK şu verileri otomatik toplar ve paylaşır:</p>
<ul><li>IP adresi (yaklaşık konum tahmini için kullanılabilir),</li><li>uygulama içi etkileşimler, örneğin reklam görüntüleme ve dokunma,</li><li>tanılama bilgileri, örneğin performans ve çökme,</li><li>cihaz ve hesap tanımlayıcıları, örneğin reklam kimliği.</li></ul>
<p>Amaçlar reklam gösterme, ölçümleme ve sahtekârlığı önlemedir. Veriler aktarım sırasında şifrelenir. Ayrıntı: <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a></p>
<h3>Seçeneklerin</h3><p>Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre’de, reklam istenmeden önce onayın sorulur. Seçimini Ayarlar, Gizlilik seçenekleri bölümünden değiştirebilirsin. Reklam kimliğini Android ayarlarından silebilir ya da sıfırlayabilirsin.</p>
<h3>Satın alma</h3><p>“Reklamları kaldır” satın alması Google Play tarafından işlenir. Ödeme bilgilerini görmeyiz. Uygulama yalnız satın almanın yapılıp yapılmadığını ve son doğrulama zamanını cihazda tutar. Doğrulama Google Play’e sorularak yapılır.</p>
<h3>Paylaşma</h3><p>Günlük sonucun ancak sen “Paylaş” dediğinde, seçtiğin uygulamaya gönderilir. Paylaşılan metin ve görsel kişisel bilgi içermez.</p>
<h3>Saklama ve silme</h3><p>Cihazdaki tüm oyun verisi, Android ayarlarından uygulama verisi silinince ya da uygulama kaldırılınca silinir. Google’ın işlediği reklam verileri Google’ın politikasına tabidir: <a href="https://policies.google.com/privacy">policies.google.com/privacy</a></p>
<h3>Çocuklar</h3><p>TEK 13 yaş ve üzeri için hazırlanmıştır, çocuklara yönelik değildir.</p>
<h3>Bu web sitesi</h3><p>Bu sitede çerez, izleyici ve üçüncü taraf betiği yoktur. Site GitHub Pages üzerinde barındırılır. GitHub, güvenlik amacıyla ziyaretçilerin IP adresini kaydedebilir: <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub gizlilik bildirimi</a></p>
<h3>Değişiklikler</h3><p>Politika değişirse bu sayfa ve yürürlük tarihi güncellenir. Eski sürümler sitenin GitHub deposunda görülebilir.</p>
<h3>İletişim</h3><p>Gizlilikle ilgili soruların için: <a href="{ISSUES}">github.com/biyonik/tek-privacy/issues</a>. Burası herkese açıktır, lütfen kişisel bilgi yazma.</p>'''),
    en=dict(
        id='en', h='Privacy policy', meta=f'Effective date: {UPDATED["en"]}. App: TEK (com.ahmetaltun.tek). Developer: biyonik on GitHub.',
        sums=[('Stays on your device', 'Your progress, settings, daily results and statistics.'), ('Processed by Google', 'Some device data to show ads, and the payment for a purchase.'), ('Never reaches us', 'We have no accounts and no server, so we cannot see your game data.')],
        body=f'''<p>TEK needs no account and does not send your game data to us. The app shows ads, and Google, which serves them, processes some device data.</p>
<h3>Data on your device</h3><p>Settings, campaign progress, daily results, statistics and a cached purchase status are stored on the device. We run no server. If Android backup is on, this data may be part of the backup in your own Google account. We have no access to it.</p>
<h3>Ads</h3><p>Ads are served with the Google Mobile Ads SDK (AdMob). According to Google, the SDK automatically collects and shares:</p>
<ul><li>IP address, which may be used to estimate general location,</li><li>in-app interactions such as ad views and taps,</li><li>diagnostic information such as performance and crashes,</li><li>device and account identifiers such as the advertising ID.</li></ul>
<p>The purposes are advertising, analytics and fraud prevention. Data is encrypted in transit. More: <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a></p>
<h3>Your choices</h3><p>In the European Economic Area, the United Kingdom and Switzerland we ask for your consent before any ad is requested. You can change it in Settings, Privacy options. You can delete or reset the advertising ID in Android settings.</p>
<h3>Purchases</h3><p>“Remove ads” is processed by Google Play. We never see payment details. The app only keeps, on the device, whether the purchase was made and when it was last verified with Google Play.</p>
<h3>Sharing</h3><p>Your daily result is sent only when you tap Share, to the app you choose. The shared text and image contain no personal data.</p>
<h3>Retention and deletion</h3><p>All game data on the device is removed when you clear the app’s data or uninstall it. Advertising data processed by Google is subject to <a href="https://policies.google.com/privacy">policies.google.com/privacy</a>.</p>
<h3>Children</h3><p>TEK is made for people aged 13 and over and is not directed at children.</p>
<h3>This website</h3><p>This site has no cookies, trackers or third-party scripts. It is hosted on GitHub Pages. GitHub may log visitors’ IP addresses for security purposes: <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a></p>
<h3>Changes</h3><p>We update this page and the effective date when the policy changes. Earlier versions can be seen in the GitHub repository of this site.</p>
<h3>Contact</h3><p>For privacy questions: <a href="{ISSUES}">github.com/biyonik/tek-privacy/issues</a>. That page is public, so please do not post personal information.</p>'''),
)


def privacy():
    def part(p, cls):
        sums = ''.join(f'<li><b>{b}</b>{s}</li>' for b, s in p['sums'])
        head2 = f'<h2>{p["h"]}</h2><p style="margin-top:10px">{p["meta"]}</p>'
        return f'<article class="{cls}" id="{p["id"]}" lang="{p["id"]}"><div class="wrap">{head2}<ul class="sum">{sums}</ul><div class="text">{p["body"]}</div></div></article>'
    desc = 'TEK oyununun gizlilik politikası. Privacy policy of the TEK puzzle game.'
    return head(TR, '../', 'TEK: Gizlilik / Privacy', desc, 'privacy/', []) + f'''<body class="doc">
<a class="skip" href="#tr">{TR['skip']}</a>
<header><div class="wrap top">{logo('../')}<a href="../">{TR['home']}</a><a href="../en/" lang="en">Home (English)</a></div>
<div class="wrap" style="padding-block:20px 56px"><h1>Oyun verin sende kalır</h1><p class="meta" lang="en">Your game data stays with you.</p><nav class="tabs" aria-label="Dil / Language"><a href="#tr">Türkçe</a><a href="#en" lang="en">English</a></nav></div></header>
<main>{part(POLICY['tr'], 'cream')}{part(POLICY['en'], 'en')}</main>
<footer><div class="wrap">{logo('../')}<a href="../">{TR['home']}</a><a href="../en/" lang="en">Home</a><a href="{ISSUES}">{TR['contact']} / Contact</a></div></footer>
</body>
</html>
'''


def missing():
    base = '/tek-privacy/'
    return head(TR, base, 'TEK: Sayfa bulunamadı', TR['desc'], '404.html', []).replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"') + f'''<body class="doc"><header class="wrap top">{logo(base)}</header><main class="wrap" style="padding-block:12vh 20vh"><h1>Bu blok yerinde yok</h1><p class="lead" style="margin:18px 0 28px">Aradığın sayfa bulunamadı. <span lang="en">This page could not be found.</span></p><nav class="tabs"><a href="{base}">{TR['home']}</a><a href="{base}privacy/">{TR['nav_privacy']}</a></nav></main></body></html>
'''


def write(path, text):
    file = ROOT / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, encoding='utf-8', newline='\n')


write('index.html', home(TR))
write('en/index.html', home(EN))
write('privacy/index.html', privacy())
write('404.html', missing())
write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{p}</loc></url>' for p in ('', 'en/', 'privacy/')) + '</urlset>\n')
write('.nojekyll', '')

import re, base64, pickle

with open('/home/claude/imgs_by_len.pkl','rb') as f:
    imgs_by_len = pickle.load(f)
with open('/mnt/user-data/uploads/IMG_1051.jpeg','rb') as f:
    new_karaoke = 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

I_HERO     = imgs_by_len[191199]
I_SALA     = imgs_by_len[254063]
I_OVEN     = imgs_by_len[325355]
I_PIZZA    = imgs_by_len[396791]
I_BEEF     = imgs_by_len[161291]
I_DESSERT  = imgs_by_len[148675]
I_COCKTAIL = imgs_by_len[125959]
I_KARAOKE  = new_karaoke

# ─── JS translations — all strings use double quotes to avoid apostrophe issues ───
JS_TRANSLATIONS = r"""
const i18n = {
  it: {
    nav_about:"Chi Siamo", nav_menu:"Menu", nav_cocktails:"Cocktail", nav_karaoke:"Karaoke",
    nav_gallery:"Galleria", nav_reviews:"Recensioni", nav_book:"Prenota",
    hero_eyebrow:"Ristorante · Pizzeria · Firenze",
    hero_sub:"Cucina italiana autentica, pizza artigianale e sapori d'Oriente",
    hero_btn1:"Scopri il Menu", hero_btn2:"Prenota un Tavolo", scroll:"Scorri",
    strip_hours:"Orari", strip_hours_val:"Tutti i giorni 11:00 - 00:00",
    strip_addr:"Indirizzo", strip_tel:"Telefono", strip_karaoke:"Karaoke",
    strip_karaoke_val:"Ogni sera incluso",
    about_eyebrow:"La Nostra Storia",
    about_title:"Tradizione e <em>Passione</em><br>nel Cuore di Firenze",
    about_quote:"\"Un luogo dove la cucina italiana incontra i sapori d'Oriente, creando un'esperienza unica.\"",
    about_body:"Rosso Fuoco e molto piu di un ristorante: e un luogo dove tradizione e innovazione si incontrano. Pizza artigianale, grandi classici italiani e cucina cinese — tutto con ingredienti freschi. Ambiente curato, karaoke serale e prezzi accessibili.",
    about_cta:"Esplora il Menu",
    menu_eyebrow:"Da Noi", menu_title:"Il Nostro <em>Menu</em>",
    menu_sub:"Tre anime in un unico ristorante: pizza, cucina italiana e cucina cinese.",
    tab_pizza:"Pizza", tab_italiana:"Cucina Italiana",
    tab_cinese:"Cucina Cinese", tab_pranzo:"Menu Pranzo",
    pranzo_tag:"Menu Completo del Giorno", pranzo_includes:"Primo + Secondo + Contorno + Acqua",
    cock_eyebrow:"Il Nostro Bar", cock_title:"Cocktail <em>& Drink</em>",
    cock_desc:"Tutti i nostri cocktail sono preparati con cura dal nostro bartender. Classici internazionali per accompagnare la tua serata.",
    kar_eyebrow:"Entertainment", kar_title:"Karaoke <em>Incluso</em>",
    kar_body:"Da Rosso Fuoco il divertimento e parte del menu. Il nostro karaoke e disponibile ogni sera senza costi aggiuntivi — canta i tuoi brani preferiti in italiano, inglese, cinese e molto altro.",
    kar_f1_t:"Maxischermo LED", kar_f1_d:"Grande schermo ad alta definizione per un'esperienza immersiva",
    kar_f2_t:"Migliaia di Canzoni", kar_f2_d:"Repertorio in italiano, inglese, cinese e non solo",
    kar_f3_t:"Ogni Sera", kar_f3_d:"Aperto tutti i giorni dalle 11:00 a mezzanotte",
    kar_f4_t:"Senza Costi Extra", kar_f4_d:"Il karaoke e completamente gratuito per tutti gli ospiti",
    gal_eyebrow:"I Nostri Piatti", gal_title:"La <em>Galleria</em>",
    rev_eyebrow:"Cosa Dicono di Noi", rev_title:"Le <em>Recensioni</em>",
    book_eyebrow:"Riserva il tuo Tavolo", book_title:"Prenota <em>Online</em>",
    book_desc:"Prenota il tuo tavolo comodamente online. Puoi anche chiamarci direttamente!",
    book_addr:"Indirizzo", book_tel:"Telefono", book_hours:"Orari",
    book_frame_title:"Prenota il Tuo Tavolo", book_frame_sub:"Sistema sicuro powered by ResOS",
    day_mon:"Lunedi", day_tue:"Martedi", day_wed:"Mercoledi", day_thu:"Giovedi",
    day_fri:"Venerdi", day_sat:"Sabato", day_sun:"Domenica",
    footer_desc:"Ristorante Pizzeria nel cuore di Peretola, Firenze. Pizza, cucina italiana, cinese e karaoke ogni sera.",
    footer_nav:"Navigazione", footer_cuisine:"Le Nostre Cucine", footer_contacts:"Contatti",
    footer_italiana:"Cucina Italiana", footer_cinese:"Cucina Cinese",
    footer_pranzo:"Menu Pranzo 10 euro", footer_bar:"Bar & Cocktail",
    footer_karaoke:"Karaoke", footer_rights:"Tutti i diritti riservati."
  },
  en: {
    nav_about:"About Us", nav_menu:"Menu", nav_cocktails:"Cocktails", nav_karaoke:"Karaoke",
    nav_gallery:"Gallery", nav_reviews:"Reviews", nav_book:"Book a Table",
    hero_eyebrow:"Restaurant · Pizzeria · Florence",
    hero_sub:"Authentic Italian cuisine, artisan pizza and Oriental flavours",
    hero_btn1:"Explore the Menu", hero_btn2:"Book a Table", scroll:"Scroll",
    strip_hours:"Hours", strip_hours_val:"Every day 11:00 AM - Midnight",
    strip_addr:"Address", strip_tel:"Phone", strip_karaoke:"Karaoke",
    strip_karaoke_val:"Every evening included",
    about_eyebrow:"Our Story",
    about_title:"Tradition and <em>Passion</em><br>in the Heart of Florence",
    about_quote:"\"A place where Italian cuisine meets Oriental flavours, creating a unique and unforgettable experience.\"",
    about_body:"Rosso Fuoco is much more than a restaurant: it is where tradition and innovation meet at the table. Artisan pizza, classic Italian dishes and Chinese cuisine — all made with fresh ingredients. Cozy atmosphere, evening karaoke and affordable prices.",
    about_cta:"Explore the Menu",
    menu_eyebrow:"With Us", menu_title:"Our <em>Menu</em>",
    menu_sub:"Three souls in one restaurant: pizza, Italian cuisine and Chinese cuisine.",
    tab_pizza:"Pizza", tab_italiana:"Italian Food",
    tab_cinese:"Chinese Food", tab_pranzo:"Lunch Menu",
    pranzo_tag:"Complete Daily Menu", pranzo_includes:"Starter + Main + Side + Water",
    cock_eyebrow:"Our Bar", cock_title:"Cocktails <em>& Drinks</em>",
    cock_desc:"All our cocktails are carefully crafted by our bartender. International classics to accompany your evening.",
    kar_eyebrow:"Entertainment", kar_title:"Karaoke <em>Included</em>",
    kar_body:"At Rosso Fuoco, fun is part of the menu. Our karaoke is available every evening at no extra cost — sing your favourite songs in Italian, English, Chinese and more.",
    kar_f1_t:"LED Big Screen", kar_f1_d:"Large high-definition screen for an immersive experience",
    kar_f2_t:"Thousands of Songs", kar_f2_d:"Songs in Italian, English, Chinese and more",
    kar_f3_t:"Every Evening", kar_f3_d:"Open every day from 11:00 AM to midnight",
    kar_f4_t:"No Extra Cost", kar_f4_d:"Karaoke is completely free for all guests",
    gal_eyebrow:"Our Dishes", gal_title:"The <em>Gallery</em>",
    rev_eyebrow:"What People Say", rev_title:"Our <em>Reviews</em>",
    book_eyebrow:"Reserve your Table", book_title:"Book <em>Online</em>",
    book_desc:"Book your table online with ease. You can also call us directly!",
    book_addr:"Address", book_tel:"Phone", book_hours:"Opening Hours",
    book_frame_title:"Book Your Table", book_frame_sub:"Secure booking powered by ResOS",
    day_mon:"Monday", day_tue:"Tuesday", day_wed:"Wednesday", day_thu:"Thursday",
    day_fri:"Friday", day_sat:"Saturday", day_sun:"Sunday",
    footer_desc:"Restaurant Pizzeria in the heart of Peretola, Florence. Pizza, Italian cuisine, Chinese cuisine and nightly karaoke.",
    footer_nav:"Navigation", footer_cuisine:"Our Cuisines", footer_contacts:"Contact",
    footer_italiana:"Italian Cuisine", footer_cinese:"Chinese Cuisine",
    footer_pranzo:"Lunch Menu 10 euro", footer_bar:"Bar & Cocktails",
    footer_karaoke:"Karaoke", footer_rights:"All rights reserved."
  },
  fr: {
    nav_about:"Qui Sommes-Nous", nav_menu:"Menu", nav_cocktails:"Cocktails", nav_karaoke:"Karaoké",
    nav_gallery:"Galerie", nav_reviews:"Avis", nav_book:"Réserver",
    hero_eyebrow:"Restaurant · Pizzeria · Florence",
    hero_sub:"Cuisine italienne authentique, pizza artisanale et saveurs d'Orient",
    hero_btn1:"Découvrir le Menu", hero_btn2:"Réserver une Table", scroll:"Défiler",
    strip_hours:"Horaires", strip_hours_val:"Tous les jours 11h - minuit",
    strip_addr:"Adresse", strip_tel:"Téléphone", strip_karaoke:"Karaoké",
    strip_karaoke_val:"Chaque soir inclus",
    about_eyebrow:"Notre Histoire",
    about_title:"Tradition et <em>Passion</em><br>au Coeur de Florence",
    about_quote:"\"Un lieu où la cuisine italienne rencontre les saveurs d'Orient, créant une expérience unique.\"",
    about_body:"Rosso Fuoco est bien plus qu'un restaurant : c'est l'endroit où tradition et innovation se retrouvent à table. Pizza artisanale, grands classiques italiens et cuisine chinoise — le tout avec des ingrédients frais.",
    about_cta:"Explorer le Menu",
    menu_eyebrow:"Chez Nous", menu_title:"Notre <em>Menu</em>",
    menu_sub:"Trois âmes dans un seul restaurant : pizza, cuisine italienne et cuisine chinoise.",
    tab_pizza:"Pizza", tab_italiana:"Cuisine Italienne",
    tab_cinese:"Cuisine Chinoise", tab_pranzo:"Menu Déjeuner",
    pranzo_tag:"Menu Complet du Jour", pranzo_includes:"Entrée + Plat + Accompagnement + Eau",
    cock_eyebrow:"Notre Bar", cock_title:"Cocktails <em>& Boissons</em>",
    cock_desc:"Tous nos cocktails sont préparés avec soin par notre barman. Classiques internationaux pour accompagner votre soirée.",
    kar_eyebrow:"Animation", kar_title:"Karaoké <em>Inclus</em>",
    kar_body:"Chez Rosso Fuoco, le divertissement fait partie du menu. Notre karaoké est disponible chaque soir sans frais supplémentaires — chantez vos chansons préférées en italien, anglais, chinois et plus encore.",
    kar_f1_t:"Grand Écran LED", kar_f1_d:"Grand écran HD pour une expérience immersive",
    kar_f2_t:"Des Milliers de Chansons", kar_f2_d:"Répertoire en italien, anglais, chinois et plus",
    kar_f3_t:"Chaque Soir", kar_f3_d:"Ouvert tous les jours de 11h à minuit",
    kar_f4_t:"Sans Frais Supplémentaires", kar_f4_d:"Le karaoké est entièrement gratuit pour tous les clients",
    gal_eyebrow:"Nos Plats", gal_title:"La <em>Galerie</em>",
    rev_eyebrow:"Ce Que l'on Dit de Nous", rev_title:"Les <em>Avis</em>",
    book_eyebrow:"Réservez Votre Table", book_title:"Réserver <em>En Ligne</em>",
    book_desc:"Réservez votre table en ligne facilement. Vous pouvez aussi nous appeler directement!",
    book_addr:"Adresse", book_tel:"Téléphone", book_hours:"Horaires d'Ouverture",
    book_frame_title:"Réserver Votre Table", book_frame_sub:"Réservation sécurisée via ResOS",
    day_mon:"Lundi", day_tue:"Mardi", day_wed:"Mercredi", day_thu:"Jeudi",
    day_fri:"Vendredi", day_sat:"Samedi", day_sun:"Dimanche",
    footer_desc:"Restaurant Pizzeria au coeur de Peretola, Florence. Pizza, cuisine italienne, chinoise et karaoké.",
    footer_nav:"Navigation", footer_cuisine:"Nos Cuisines", footer_contacts:"Contact",
    footer_italiana:"Cuisine Italienne", footer_cinese:"Cuisine Chinoise",
    footer_pranzo:"Menu Déjeuner 10 euro", footer_bar:"Bar & Cocktails",
    footer_karaoke:"Karaoké", footer_rights:"Tous droits réservés."
  },
  zh: {
    nav_about:"关于我们", nav_menu:"菜单", nav_cocktails:"鸡尾酒", nav_karaoke:"卡拉OK",
    nav_gallery:"图库", nav_reviews:"评价", nav_book:"预订",
    hero_eyebrow:"餐厅 · 比萨店 · 佛罗伦萨",
    hero_sub:"正宗意大利美食、手工比萨与东方风味",
    hero_btn1:"查看菜单", hero_btn2:"预订餐桌", scroll:"向下滚动",
    strip_hours:"营业时间", strip_hours_val:"每天 11:00 - 凌晨",
    strip_addr:"地址", strip_tel:"电话", strip_karaoke:"卡拉OK",
    strip_karaoke_val:"每晚免费包含",
    about_eyebrow:"我们的故事",
    about_title:"传统与<em>激情</em><br>在佛罗伦萨的心脏",
    about_quote:"\"一个意大利美食与东方风味相遇的地方，创造独特难忘的体验。\"",
    about_body:"罗索富科不仅仅是一家餐厅：这是传统与创新在餐桌上相遇的地方。手工比萨、意大利经典菜肴和中国菜——所有食材均新鲜制作。温馨环境、夜间卡拉OK，价格实惠。",
    about_cta:"查看菜单",
    menu_eyebrow:"我们提供", menu_title:"我们的<em>菜单</em>",
    menu_sub:"一家餐厅三种风味：比萨、意大利菜和中国菜。",
    tab_pizza:"比萨", tab_italiana:"意大利菜",
    tab_cinese:"中国菜", tab_pranzo:"午餐套餐",
    pranzo_tag:"每日套餐", pranzo_includes:"第一道 + 第二道 + 配菜 + 水",
    cock_eyebrow:"我们的酒吧", cock_title:"鸡尾酒<em>与饮品</em>",
    cock_desc:"我们所有鸡尾酒都由调酒师精心调制。国际经典鸡尾酒，为您的夜晚增添色彩。",
    kar_eyebrow:"娱乐活动", kar_title:"卡拉OK <em>免费包含</em>",
    kar_body:"在罗索富科，娱乐是菜单的一部分。我们的卡拉OK每晚开放，无需额外费用——用意大利语、英语、中文等演唱您最喜爱的歌曲。",
    kar_f1_t:"LED大屏幕", kar_f1_d:"高清大屏幕带来沉浸式体验",
    kar_f2_t:"数千首歌曲", kar_f2_d:"意大利语、英语、中文等曲目",
    kar_f3_t:"每晚开放", kar_f3_d:"每天11:00至凌晨营业",
    kar_f4_t:"无额外费用", kar_f4_d:"所有顾客免费享用卡拉OK",
    gal_eyebrow:"我们的菜品", gal_title:"<em>图库</em>",
    rev_eyebrow:"顾客评价", rev_title:"<em>评价</em>",
    book_eyebrow:"预订您的餐桌", book_title:"<em>在线</em>预订",
    book_desc:"方便地在线预订餐桌。您也可以直接致电我们！",
    book_addr:"地址", book_tel:"电话", book_hours:"营业时间",
    book_frame_title:"预订餐桌", book_frame_sub:"通过ResOS安全预订",
    day_mon:"周一", day_tue:"周二", day_wed:"周三", day_thu:"周四",
    day_fri:"周五", day_sat:"周六", day_sun:"周日",
    footer_desc:"位于佛罗伦萨佩雷托拉的餐厅。比萨、意大利菜、中国菜和卡拉OK。",
    footer_nav:"导航", footer_cuisine:"我们的美食", footer_contacts:"联系方式",
    footer_italiana:"意大利菜", footer_cinese:"中国菜",
    footer_pranzo:"午餐套餐 10欧元", footer_bar:"酒吧与鸡尾酒",
    footer_karaoke:"卡拉OK", footer_rights:"版权所有。"
  }
};
"""

HTML = f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Rosso Fuoco – Ristorante Pizzeria Firenze</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400;1,700&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,300;1,400&family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
:root{{
  --rosso:#C0392B;--rosso-dk:#96281B;
  --oro:#C9A84C;--oro-lt:#F0D080;
  --crema:#FDF6EC;--crema-dk:#F5EAD5;
  --marrone:#5C3317;--marrone-lt:#8B5A2B;
  --grigio:#6B6B6B;--bianco:#FFF;--nero:#1A1A1A;--testo:#333;
}}
*{{margin:0;padding:0;box-sizing:border-box;}}
html{{scroll-behavior:smooth;}}
body{{font-family:'Montserrat',sans-serif;background:var(--crema);color:var(--testo);overflow-x:hidden;}}
::-webkit-scrollbar{{width:5px;}}::-webkit-scrollbar-track{{background:var(--crema);}}::-webkit-scrollbar-thumb{{background:var(--rosso);border-radius:3px;}}

/* NAV */
nav{{position:fixed;top:0;left:0;right:0;z-index:200;display:flex;align-items:center;justify-content:space-between;padding:0 60px;height:72px;background:rgba(253,246,236,0.97);backdrop-filter:blur(10px);border-bottom:1px solid rgba(192,57,43,0.1);transition:box-shadow .3s;}}
nav.scrolled{{box-shadow:0 4px 30px rgba(92,51,23,.12);}}
.nav-logo{{font-family:'Playfair Display',serif;font-size:1.5rem;font-weight:900;color:var(--rosso);letter-spacing:1px;text-decoration:none;flex-shrink:0;}}
.nav-logo span{{color:var(--oro);}}
.nav-links{{display:flex;gap:22px;list-style:none;align-items:center;}}
.nav-links a{{font-size:.62rem;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:var(--marrone);text-decoration:none;transition:color .2s;position:relative;white-space:nowrap;}}
.nav-links a::after{{content:'';position:absolute;bottom:-3px;left:0;right:0;height:2px;background:var(--rosso);transform:scaleX(0);transition:transform .3s;transform-origin:left;}}
.nav-links a:hover{{color:var(--rosso);}}
.nav-links a:hover::after{{transform:scaleX(1);}}
.nav-cta{{background:var(--rosso)!important;color:var(--bianco)!important;padding:9px 18px;border-radius:2px;}}
.nav-cta::after{{display:none!important;}}
.nav-cta:hover{{background:var(--rosso-dk)!important;color:var(--bianco)!important;}}

/* LANG */
.lang-sw{{display:flex;gap:5px;align-items:center;flex-shrink:0;}}
.lang-btn{{background:none;border:1px solid rgba(92,51,23,.25);border-radius:2px;padding:4px 7px;font-size:.58rem;font-weight:600;letter-spacing:1px;cursor:pointer;color:var(--marrone);transition:all .2s;font-family:'Montserrat',sans-serif;line-height:1;}}
.lang-btn:hover,.lang-btn.active{{background:var(--rosso);color:var(--bianco);border-color:var(--rosso);}}

/* HAMBURGER */
.hamburger{{display:none;flex-direction:column;gap:5px;cursor:pointer;background:none;border:none;padding:4px;}}
.hamburger span{{display:block;width:24px;height:2px;background:var(--marrone);transition:.3s;}}

/* MOBILE MENU */
.mob-menu{{display:none;position:fixed;inset:0;z-index:199;background:var(--crema);flex-direction:column;align-items:center;justify-content:center;gap:26px;}}
.mob-menu.open{{display:flex;}}
.mob-menu a{{font-family:'Playfair Display',serif;font-size:1.7rem;color:var(--marrone);text-decoration:none;font-weight:700;}}
.mob-menu a:hover{{color:var(--rosso);}}
.mob-close{{position:absolute;top:22px;right:22px;background:none;border:none;font-size:1.8rem;cursor:pointer;color:var(--marrone);}}
.mob-lang{{display:flex;gap:8px;margin-top:10px;}}

/* HERO */
#hero{{position:relative;height:100vh;min-height:640px;display:flex;align-items:center;justify-content:center;overflow:hidden;text-align:center;margin-top:0;}}
.hero-bg{{position:absolute;inset:0;background-image:url('{I_HERO}');background-size:cover;background-position:center;}}
.hero-ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,8,3,.62) 0%,rgba(20,8,3,.28) 50%,rgba(20,8,3,.80) 100%);}}
.hero-c{{position:relative;z-index:2;animation:fadeUp .9s ease both;padding:0 20px;}}
.hero-ey{{font-size:.65rem;letter-spacing:5px;font-weight:600;color:var(--oro-lt);text-transform:uppercase;margin-bottom:18px;display:flex;align-items:center;justify-content:center;gap:14px;}}
.hero-ey::before,.hero-ey::after{{content:'';width:36px;height:1px;background:var(--oro-lt);}}
.hero-title{{font-family:'Playfair Display',serif;font-size:clamp(3.2rem,8vw,6.5rem);font-weight:900;color:var(--bianco);line-height:1;letter-spacing:-1px;margin-bottom:8px;}}
.hero-title em{{color:var(--oro-lt);font-style:italic;}}
.hero-sub{{font-family:'Cormorant Garamond',serif;font-size:clamp(1rem,2.2vw,1.4rem);color:rgba(255,255,255,.78);font-style:italic;margin-bottom:38px;font-weight:300;}}
.hero-btns{{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;}}
.btn-p{{background:var(--rosso);color:var(--bianco);padding:14px 32px;text-decoration:none;font-size:.68rem;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;border-radius:2px;transition:background .25s,transform .2s;display:inline-block;}}
.btn-p:hover{{background:var(--rosso-dk);transform:translateY(-2px);}}
.btn-s{{border:1px solid rgba(255,255,255,.6);color:var(--bianco);padding:14px 32px;text-decoration:none;font-size:.68rem;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;border-radius:2px;transition:all .25s;display:inline-block;}}
.btn-s:hover{{border-color:var(--bianco);background:rgba(255,255,255,.1);}}
.hero-scroll{{position:absolute;bottom:32px;left:50%;transform:translateX(-50%);z-index:2;display:flex;flex-direction:column;align-items:center;gap:8px;animation:bounce 2s infinite;}}
.hero-scroll span{{font-size:.55rem;letter-spacing:3px;text-transform:uppercase;color:rgba(255,255,255,.5);}}
.scroll-line{{width:1px;height:42px;background:linear-gradient(var(--oro-lt),transparent);}}

/* INFO STRIP */
.info-strip{{background:var(--rosso);color:var(--bianco);display:grid;grid-template-columns:repeat(4,1fr);text-align:center;}}
.is-item{{padding:24px 16px;border-right:1px solid rgba(255,255,255,.15);}}
.is-item:last-child{{border-right:none;}}
.is-icon{{font-size:1.25rem;margin-bottom:6px;}}
.is-label{{font-size:.52rem;letter-spacing:2.5px;text-transform:uppercase;opacity:.7;margin-bottom:4px;}}
.is-val{{font-family:'Cormorant Garamond',serif;font-size:1rem;font-weight:600;}}

/* SECTION COMMONS */
section{{padding:96px 60px;}}
.ey{{font-size:.6rem;letter-spacing:4px;font-weight:600;text-transform:uppercase;color:var(--rosso);display:flex;align-items:center;gap:12px;margin-bottom:14px;}}
.ey::after{{content:'';flex:1;max-width:56px;height:1px;background:var(--rosso);}}
.sec-title{{font-family:'Playfair Display',serif;font-size:clamp(1.8rem,3.5vw,2.8rem);font-weight:700;color:var(--marrone);line-height:1.15;margin-bottom:16px;}}
.sec-title em{{color:var(--rosso);font-style:italic;}}
.sec-body{{font-family:'Cormorant Garamond',serif;font-size:1.15rem;font-weight:300;line-height:1.8;color:var(--grigio);max-width:540px;}}

/* CHI SIAMO */
#about{{background:var(--bianco);display:grid;grid-template-columns:1fr 1fr;gap:76px;align-items:center;}}
.ab-imgs{{position:relative;height:500px;}}
.ab-main{{position:absolute;top:0;left:0;right:56px;bottom:56px;width:calc(100% - 56px);height:calc(100% - 56px);object-fit:cover;border-radius:4px;}}
.ab-acc{{position:absolute;bottom:0;right:0;width:54%;height:54%;object-fit:cover;border-radius:4px;border:5px solid var(--bianco);box-shadow:0 18px 50px rgba(92,51,23,.22);}}
.ab-badge{{position:absolute;top:26px;right:40px;z-index:2;background:var(--rosso);color:var(--bianco);width:90px;height:90px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:'Playfair Display',serif;box-shadow:0 8px 28px rgba(192,57,43,.35);}}
.ab-badge .num{{font-size:1.6rem;font-weight:900;line-height:1;}}
.ab-badge .lbl{{font-size:.44rem;letter-spacing:1px;text-align:center;line-height:1.3;}}
.ab-stars{{display:flex;gap:4px;margin:16px 0;}}
.ab-stars span{{color:var(--oro);font-size:.9rem;}}
.ab-quote{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:1.2rem;color:var(--marrone-lt);line-height:1.7;border-left:3px solid var(--oro);padding-left:18px;margin:24px 0;}}

/* MENU */
#menu{{background:var(--crema);}}
.menu-hd{{text-align:center;margin-bottom:50px;}}
.menu-hd .ey{{justify-content:center;}}
.menu-hd .ey::after,.menu-hd .ey::before{{content:'';flex:1;max-width:56px;height:1px;background:var(--rosso);}}
.menu-tabs{{display:flex;justify-content:center;margin-bottom:44px;border-bottom:2px solid rgba(92,51,23,.1);flex-wrap:wrap;}}
.m-tab{{padding:12px 24px;cursor:pointer;background:none;border:none;font-family:'Montserrat',sans-serif;font-size:.62rem;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:var(--grigio);transition:color .2s;border-bottom:2px solid transparent;margin-bottom:-2px;}}
.m-tab:hover{{color:var(--rosso);}}
.m-tab.active{{color:var(--rosso);border-bottom-color:var(--rosso);}}
.m-panel{{display:none;animation:fadeIn .4s ease;}}
.m-panel.active{{display:block;}}
.m-cat{{margin-bottom:48px;}}
.m-cat-title{{font-family:'Playfair Display',serif;font-style:italic;font-size:1.45rem;color:var(--marrone);margin-bottom:22px;padding-bottom:10px;border-bottom:1px solid rgba(92,51,23,.12);display:flex;align-items:center;gap:12px;}}
.m-cat-title::after{{content:'';flex:1;height:1px;background:rgba(201,168,76,.3);}}
.m-grid{{display:grid;grid-template-columns:1fr 1fr;gap:0;}}
.m-item{{display:flex;justify-content:space-between;align-items:start;padding:15px 0;border-bottom:1px solid rgba(92,51,23,.07);gap:16px;transition:padding-left .2s;}}
.m-item:hover{{padding-left:8px;}}
.m-name{{font-family:'Cormorant Garamond',serif;font-size:1.08rem;font-weight:600;color:var(--marrone);margin-bottom:2px;}}
.m-desc{{font-size:.66rem;color:var(--grigio);font-style:italic;line-height:1.4;}}
.m-price{{font-family:'Playfair Display',serif;font-weight:700;color:var(--rosso);font-size:.9rem;white-space:nowrap;padding-top:2px;flex-shrink:0;}}

/* COCKTAILS */
#cocktails{{background:var(--nero);}}
#cocktails .ey{{color:var(--oro-lt);}}
#cocktails .ey::after{{background:var(--oro-lt);}}
#cocktails .sec-title{{color:var(--bianco);}}
#cocktails .sec-title em{{color:var(--oro-lt);}}
.ck-layout{{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center;margin-top:46px;}}
.ck-img{{position:relative;height:460px;border-radius:4px;overflow:hidden;}}
.ck-img img{{width:100%;height:100%;object-fit:cover;}}
.ck-img-ov{{position:absolute;inset:0;background:linear-gradient(135deg,rgba(192,57,43,.2),rgba(201,168,76,.1));}}
.ck-badge{{position:absolute;top:22px;right:22px;background:var(--oro);color:var(--nero);width:76px;height:76px;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:'Playfair Display',serif;font-weight:900;}}
.ck-badge .num{{font-size:1.5rem;line-height:1;}}
.ck-badge .lbl{{font-size:.42rem;letter-spacing:1px;text-transform:uppercase;text-align:center;}}
.ck-list{{display:grid;grid-template-columns:1fr 1fr;gap:0;}}
.ck-item{{padding:13px 0;border-bottom:1px solid rgba(255,255,255,.08);display:flex;justify-content:space-between;align-items:center;gap:12px;transition:padding-left .2s;}}
.ck-item:hover{{padding-left:8px;}}
.ck-name{{font-family:'Cormorant Garamond',serif;font-size:1.08rem;color:rgba(255,255,255,.85);font-weight:600;}}
.ck-price{{font-family:'Playfair Display',serif;color:var(--oro);font-size:.88rem;font-weight:700;}}
.ck-desc{{font-family:'Cormorant Garamond',serif;font-size:1.1rem;color:rgba(255,255,255,.58);font-style:italic;line-height:1.7;margin-bottom:28px;}}

/* KARAOKE */
#karaoke{{background:var(--crema-dk);}}
.kar-layout{{display:grid;grid-template-columns:1fr 1fr;gap:66px;align-items:center;}}
.kar-text{{}}
.kar-img{{position:relative;height:440px;border-radius:4px;overflow:hidden;}}
.kar-img img{{width:100%;height:100%;object-fit:cover;}}
.kar-img-ov{{position:absolute;inset:0;background:linear-gradient(0deg,rgba(20,8,3,.35),transparent);}}
.kar-feats{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:28px;}}
.kar-feat{{background:var(--bianco);padding:18px;border-radius:4px;box-shadow:0 4px 18px rgba(92,51,23,.07);}}
.kar-feat-title{{font-family:'Playfair Display',serif;font-size:.9rem;color:var(--marrone);margin-bottom:4px;font-weight:700;}}
.kar-feat-desc{{font-size:.66rem;color:var(--grigio);line-height:1.4;}}

/* GALLERY */
#gallery{{background:var(--marrone);}}
#gallery .ey{{color:var(--oro-lt);}}
#gallery .ey::after{{background:var(--oro-lt);}}
#gallery .sec-title{{color:var(--bianco);}}
#gallery .sec-title em{{color:var(--oro-lt);}}
.gal-hd{{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:32px;}}
.gal-grid{{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:230px 230px;gap:10px;}}
.gal-item{{overflow:hidden;border-radius:3px;position:relative;cursor:pointer;}}
.gal-item:first-child{{grid-row:1/3;}}
.gal-item img{{width:100%;height:100%;object-fit:cover;transition:transform .5s,filter .4s;}}
.gal-item:hover img{{transform:scale(1.07);filter:brightness(.82);}}
.gal-ov{{position:absolute;inset:0;background:rgba(20,8,3,.2);opacity:0;transition:opacity .3s;display:flex;align-items:center;justify-content:center;}}
.gal-item:hover .gal-ov{{opacity:1;}}
.gal-ov-icon{{font-size:1.8rem;}}

/* REVIEWS */
#reviews{{background:var(--bianco);}}
.rev-hd{{text-align:center;margin-bottom:50px;}}
.rev-hd .ey{{justify-content:center;}}
.rev-hd .ey::after,.rev-hd .ey::before{{content:'';flex:1;max-width:56px;height:1px;background:var(--rosso);}}
.rev-grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;}}
.rev-card{{background:var(--crema);border-radius:4px;padding:30px 26px;box-shadow:0 4px 20px rgba(92,51,23,.06);transition:transform .3s,box-shadow .3s;}}
.rev-card:hover{{transform:translateY(-5px);box-shadow:0 12px 34px rgba(92,51,23,.12);}}
.rev-qmark{{font-family:'Playfair Display',serif;font-size:4rem;color:var(--rosso);opacity:.12;line-height:.75;margin-bottom:-12px;}}
.rev-text{{font-family:'Cormorant Garamond',serif;font-size:1.08rem;font-style:italic;line-height:1.7;color:var(--marrone);margin-bottom:20px;}}
.rev-foot{{display:flex;justify-content:space-between;align-items:center;}}
.rev-author{{font-weight:600;font-size:.72rem;color:var(--marrone);}}
.rev-date{{font-size:.6rem;color:var(--grigio);margin-top:2px;}}
.rev-stars{{display:flex;gap:2px;}}
.rev-stars span{{color:var(--oro);font-size:.78rem;}}
.rev-scores{{display:flex;gap:10px;margin-top:12px;padding-top:12px;border-top:1px solid rgba(92,51,23,.07);flex-wrap:wrap;}}
.rev-score{{font-size:.57rem;letter-spacing:.3px;color:var(--grigio);}}
.rev-score strong{{color:var(--rosso);}}

/* BOOKING */
#book{{background:var(--crema);}}
.book-layout{{display:grid;grid-template-columns:1fr 1fr;gap:76px;align-items:start;}}
.book-details{{display:flex;flex-direction:column;gap:20px;margin-top:28px;}}
.book-det{{display:flex;gap:15px;align-items:flex-start;}}
.book-icon{{width:40px;height:40px;background:var(--rosso);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:.95rem;flex-shrink:0;color:var(--bianco);}}
.book-det-text strong{{display:block;font-size:.62rem;letter-spacing:2px;text-transform:uppercase;color:var(--marrone);margin-bottom:3px;}}
.book-det-text span{{font-family:'Cormorant Garamond',serif;font-size:1.08rem;color:var(--grigio);line-height:1.5;}}
.hr-table{{width:100%;border-collapse:collapse;margin-top:6px;}}
.hr-table td{{padding:4px 0;font-size:.78rem;color:var(--grigio);border-bottom:1px solid rgba(92,51,23,.06);}}
.hr-table td:first-child{{font-weight:600;color:var(--marrone);width:95px;}}
.book-frame{{background:var(--bianco);border-radius:4px;overflow:hidden;box-shadow:0 8px 45px rgba(92,51,23,.09);}}
.book-frame-hd{{background:var(--rosso);padding:18px 26px;}}
.book-frame-hd h3{{font-family:'Playfair Display',serif;font-size:1.35rem;color:var(--bianco);margin-bottom:3px;}}
.book-frame-hd p{{font-size:.68rem;color:rgba(255,255,255,.72);}}
.book-widget{{padding:30px 26px;display:flex;flex-direction:column;align-items:center;gap:14px;min-height:160px;justify-content:center;}}
.book-widget .resos-booking-widget{{display:inline-block;background:var(--rosso);color:var(--bianco)!important;padding:15px 38px;text-decoration:none;font-family:'Montserrat',sans-serif;font-size:.72rem;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;border-radius:2px;transition:background .2s,transform .15s;}}
.book-widget .resos-booking-widget:hover{{background:var(--rosso-dk);transform:translateY(-2px);}}

/* FOOTER */
footer{{background:var(--nero);color:rgba(255,255,255,.55);padding:56px 60px 26px;}}
.foot-grid{{display:grid;grid-template-columns:2fr 1fr 1fr 1.2fr;gap:40px;margin-bottom:40px;}}
.foot-logo{{font-family:'Playfair Display',serif;font-size:1.4rem;font-weight:900;color:var(--bianco);margin-bottom:12px;}}
.foot-logo span{{color:var(--oro);}}
.foot-desc{{font-family:'Cormorant Garamond',serif;font-size:.92rem;font-style:italic;line-height:1.8;color:rgba(255,255,255,.42);}}
.foot-col-title{{font-size:.6rem;letter-spacing:3px;text-transform:uppercase;font-weight:600;color:var(--bianco);margin-bottom:16px;}}
.foot-links{{list-style:none;}}
.foot-links li{{margin-bottom:8px;}}
.foot-links a{{font-size:.78rem;color:rgba(255,255,255,.5);text-decoration:none;transition:color .2s;}}
.foot-links a:hover{{color:var(--oro);}}
.foot-ci{{display:flex;gap:9px;margin-bottom:9px;align-items:flex-start;}}
.foot-ci span{{font-size:.8rem;line-height:1.4;}}
.soc-links{{display:flex;gap:9px;margin-top:16px;}}
.soc-link{{width:34px;height:34px;border-radius:50%;border:1px solid rgba(255,255,255,.14);display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,.5);font-size:.8rem;text-decoration:none;transition:all .2s;}}
.soc-link:hover{{border-color:var(--oro);color:var(--oro);}}
.foot-bot{{border-top:1px solid rgba(255,255,255,.08);padding-top:24px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;}}
.foot-bot p{{font-size:.68rem;}}
.foot-bot a{{color:var(--oro);text-decoration:none;}}

/* ANIMATIONS */
@keyframes fadeUp{{from{{opacity:0;transform:translateY(26px);}}to{{opacity:1;transform:none;}}}}
@keyframes fadeIn{{from{{opacity:0;}}to{{opacity:1;}}}}
@keyframes bounce{{0%,100%{{transform:translateX(-50%) translateY(0);}}50%{{transform:translateX(-50%) translateY(7px);}}}}
.reveal{{opacity:0;transform:translateY(24px);transition:opacity .7s ease,transform .7s ease;}}
.reveal.visible{{opacity:1;transform:none;}}

/* RESPONSIVE */
@media(max-width:1100px){{
  nav{{padding:0 32px;}}
  .nav-links{{gap:14px;}}
  section{{padding:76px 32px;}}
  #about{{grid-template-columns:1fr;}}
  .book-layout{{grid-template-columns:1fr;}}
  .ck-layout{{grid-template-columns:1fr;}}
  .kar-layout{{grid-template-columns:1fr;}}
  .gal-grid{{grid-template-columns:1fr 1fr;grid-template-rows:auto;}}
  .gal-item:first-child{{grid-row:auto;}}
  .foot-grid{{grid-template-columns:1fr 1fr;gap:28px;}}
  .rev-grid{{grid-template-columns:1fr;max-width:480px;margin:0 auto;}}
  .info-strip{{grid-template-columns:1fr 1fr;}}
  .m-grid{{grid-template-columns:1fr;}}
}}
@media(max-width:768px){{
  nav{{padding:0 18px;height:64px;}}
  .nav-links{{display:none;}}
  .lang-sw{{display:none;}}
  .hamburger{{display:flex;}}
  section{{padding:66px 18px;}}
  #about,#book,#cocktails,#gallery,#karaoke{{padding:66px 18px;}}
  .hero-title{{font-size:2.8rem;}}
  .foot-grid{{grid-template-columns:1fr;}}
  .info-strip{{grid-template-columns:1fr 1fr;}}
  .kar-img{{height:280px;}}
  .ck-list{{grid-template-columns:1fr;}}
  .gal-grid{{grid-template-columns:1fr;height:auto;}}
  .kar-feats{{grid-template-columns:1fr;}}
  .ab-imgs{{height:360px;}}
}}
</style>
</head>
<body>

<!-- NAV -->
<nav id="navbar">
  <a href="#hero" class="nav-logo">Rosso <span>Fuoco</span></a>
  <ul class="nav-links">
    <li><a href="#about" data-i18n="nav_about">Chi Siamo</a></li>
    <li><a href="#menu" data-i18n="nav_menu">Menu</a></li>
    <li><a href="#cocktails" data-i18n="nav_cocktails">Cocktail</a></li>
    <li><a href="#karaoke" data-i18n="nav_karaoke">Karaoke</a></li>
    <li><a href="#gallery" data-i18n="nav_gallery">Galleria</a></li>
    <li><a href="#reviews" data-i18n="nav_reviews">Recensioni</a></li>
    <li><a href="#book" class="nav-cta" data-i18n="nav_book">Prenota</a></li>
    <div class="lang-sw">
      <button class="lang-btn active" onclick="setLang('it')">IT</button>
      <button class="lang-btn" onclick="setLang('en')">EN</button>
      <button class="lang-btn" onclick="setLang('fr')">FR</button>
      <button class="lang-btn" onclick="setLang('zh')">中文</button>
    </div>
  </ul>
  <button class="hamburger" id="hbg" aria-label="Menu">
    <span></span><span></span><span></span>
  </button>
</nav>

<!-- MOBILE MENU -->
<div class="mob-menu" id="mobMenu">
  <button class="mob-close" id="mobClose">✕</button>
  <a href="#about" class="mob-link" data-i18n="nav_about">Chi Siamo</a>
  <a href="#menu" class="mob-link" data-i18n="nav_menu">Menu</a>
  <a href="#cocktails" class="mob-link" data-i18n="nav_cocktails">Cocktail</a>
  <a href="#karaoke" class="mob-link" data-i18n="nav_karaoke">Karaoke</a>
  <a href="#gallery" class="mob-link" data-i18n="nav_gallery">Galleria</a>
  <a href="#reviews" class="mob-link" data-i18n="nav_reviews">Recensioni</a>
  <a href="#book" class="mob-link" data-i18n="nav_book">Prenota</a>
  <div class="mob-lang">
    <button class="lang-btn active" onclick="setLang('it')">IT</button>
    <button class="lang-btn" onclick="setLang('en')">EN</button>
    <button class="lang-btn" onclick="setLang('fr')">FR</button>
    <button class="lang-btn" onclick="setLang('zh')">中文</button>
  </div>
</div>

<!-- HERO -->
<section id="hero">
  <div class="hero-bg"></div>
  <div class="hero-ov"></div>
  <div class="hero-c">
    <div class="hero-ey" data-i18n="hero_eyebrow">Ristorante · Pizzeria · Firenze</div>
    <h1 class="hero-title">Rosso <em>Fuoco</em></h1>
    <p class="hero-sub" data-i18n="hero_sub">Cucina italiana autentica, pizza artigianale e sapori d'Oriente</p>
    <div class="hero-btns">
      <a href="#menu" class="btn-p" data-i18n="hero_btn1">Scopri il Menu</a>
      <a href="#book" class="btn-s" data-i18n="hero_btn2">Prenota un Tavolo</a>
    </div>
  </div>
  <div class="hero-scroll">
    <span data-i18n="scroll">Scorri</span>
    <div class="scroll-line"></div>
  </div>
</section>

<!-- INFO STRIP -->
<div class="info-strip">
  <div class="is-item"><div class="is-icon">&#128336;</div><div class="is-label" data-i18n="strip_hours">Orari</div><div class="is-val" data-i18n="strip_hours_val">Tutti i giorni 11:00 - 00:00</div></div>
  <div class="is-item"><div class="is-icon">&#128205;</div><div class="is-label" data-i18n="strip_addr">Indirizzo</div><div class="is-val">Via Primo Settembre 27/A</div></div>
  <div class="is-item"><div class="is-icon">&#128222;</div><div class="is-label" data-i18n="strip_tel">Telefono</div><div class="is-val">+39 055 936 1547</div></div>
  <div class="is-item"><div class="is-icon">&#127908;</div><div class="is-label" data-i18n="strip_karaoke">Karaoke</div><div class="is-val" data-i18n="strip_karaoke_val">Ogni sera incluso</div></div>
</div>

<!-- CHI SIAMO -->
<section id="about">
  <div class="ab-imgs reveal">
    <img class="ab-main" src="{I_SALA}" alt="Interno del ristorante">
    <img class="ab-acc" src="{I_OVEN}" alt="Forno a legna">
    <div class="ab-badge"><span class="num">&#9733;</span><span class="lbl">TOP<br>RATED</span></div>
  </div>
  <div class="reveal">
    <div class="ey" data-i18n="about_eyebrow">La Nostra Storia</div>
    <h2 class="sec-title" data-i18n="about_title">Tradizione e <em>Passione</em><br>nel Cuore di Firenze</h2>
    <div class="ab-stars"><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span></div>
    <blockquote class="ab-quote" data-i18n="about_quote">"Un luogo dove la cucina italiana incontra i sapori d'Oriente, creando un'esperienza unica."</blockquote>
    <p class="sec-body" data-i18n="about_body">Rosso Fuoco e molto piu di un ristorante: e un luogo dove tradizione e innovazione si incontrano. Pizza artigianale, grandi classici italiani e cucina cinese — tutto con ingredienti freschi. Ambiente curato, karaoke serale e prezzi accessibili.</p>
    <br>
    <a href="#menu" class="btn-p" style="margin-top:12px;display:inline-block" data-i18n="about_cta">Esplora il Menu</a>
  </div>
</section>

<!-- MENU -->
<section id="menu">
  <div class="menu-hd">
    <div class="ey" data-i18n="menu_eyebrow">Da Noi</div>
    <h2 class="sec-title" data-i18n="menu_title">Il Nostro <em>Menu</em></h2>
    <p class="sec-body" style="margin:0 auto;text-align:center" data-i18n="menu_sub">Tre anime in un unico ristorante: pizza, cucina italiana e cucina cinese.</p>
  </div>
  <div class="menu-tabs">
    <button class="m-tab active" data-tab="pizza" data-i18n="tab_pizza">Pizza</button>
    <button class="m-tab" data-tab="italiana" data-i18n="tab_italiana">Cucina Italiana</button>
    <button class="m-tab" data-tab="cinese" data-i18n="tab_cinese">Cucina Cinese</button>
    <button class="m-tab" data-tab="pranzo" data-i18n="tab_pranzo">Menu Pranzo</button>
  </div>

  <!-- PIZZA PANEL -->
  <div class="m-panel active" id="tab-pizza">
    <div class="m-cat">
      <h3 class="m-cat-title">Pizza Rossa</h3>
      <div class="m-grid">
        <div class="m-item"><div><div class="m-name">Pizza Margherita</div><div class="m-desc">Pomodoro, mozzarella, basilico</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Marinara</div><div class="m-desc">Pomodoro, origano, olio all'aglio</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Bufala</div><div class="m-desc">Pomodoro, mozzarella di bufala, basilico</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Wurstel</div><div class="m-desc">Pomodoro, mozzarella, wurstel</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Wurstel e Patatine</div><div class="m-desc">Pomodoro, mozzarella, wurstel, patatine</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Rosso Fuoco</div><div class="m-desc">Pomodoro, mozzarella, salame piccante, 'nduja</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Maialona</div><div class="m-desc">Pomodoro, mozzarella, prosciutto cotto, wurstel, salsiccia, salame piccante</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Napoli</div><div class="m-desc">Pomodoro, mozzarella, acciughe, capperi, origano</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Parmigiana</div><div class="m-desc">Pomodoro, mozzarella, melanzane, parmigiano, prosciutto cotto</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Tonno e Cipolla</div><div class="m-desc">Pomodoro, mozzarella, tonno, cipolla</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Norma</div><div class="m-desc">Pomodoro, mozzarella, ricotta, melanzane fritte</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Vegetariana</div><div class="m-desc">Pomodoro, mozzarella, zucchine, melanzane, peperoni, funghi, olive, carciofi</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza 4 Stagioni</div><div class="m-desc">Pomodoro, mozzarella, olive nere, funghi, prosciutto cotto, carciofi</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza 4 Formaggi</div><div class="m-desc">Pomodoro, mozzarella, gorgonzola, stracchino, grana, scamorza</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Salsiccia</div><div class="m-desc">Pomodoro, mozzarella, salsiccia</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Salsiccia e Cipolle</div><div class="m-desc">Pomodoro, mozzarella, salsiccia, cipolle</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Friarielli e Salsiccia</div><div class="m-desc">Mozzarella, friarielli, salsiccia</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Speck e Mascarpone</div><div class="m-desc">Pomodoro, mozzarella, speck, mascarpone</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Golosa</div><div class="m-desc">Pomodoro, mozzarella, prosciutto crudo, scamorza</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Fiorentina</div><div class="m-desc">Pomodoro, salame toscano, peperoni, olive</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Principessa</div><div class="m-desc">Pomodoro, stracchino, funghi porcini</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Frutti di Mare</div><div class="m-desc">Pomodoro, mozzarella, frutti di mare</div></div><div class="m-price">&#8364; 10,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Prosciutto e Funghi</div><div class="m-desc">Pomodoro, mozzarella, prosciutto, funghi</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Funghi</div><div class="m-desc">Pomodoro, mozzarella, funghi champignon</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Porcini</div><div class="m-desc">Pomodoro, mozzarella, porcini</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Capricciosa</div><div class="m-desc">Wurstel, funghi, olive, carciofi, prosciutto cotto</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Salmone</div><div class="m-desc">Mozzarella, salmone, rucola</div></div><div class="m-price">&#8364; 9,00</div></div>
      </div>
    </div>
    <div class="m-cat">
      <h3 class="m-cat-title">Pizza Bianca</h3>
      <div class="m-grid">
        <div class="m-item"><div><div class="m-name">Pizza Prosciutto Cotto</div><div class="m-desc">Mozzarella, prosciutto cotto</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Prosciutto Crudo</div><div class="m-desc">Mozzarella, prosciutto crudo</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Primavera</div><div class="m-desc">Mozzarella, rucola, bufala, prosciutto crudo, pomodorini</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Salame Piccante</div><div class="m-desc">Mozzarella, salame piccante</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Campagnola</div><div class="m-desc">Mozzarella, salame piccante, funghi, zucchine, peperoni, olive</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Paradiso</div><div class="m-desc">Mozzarella, prosciutto cotto, carciofi</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Badia</div><div class="m-desc">Focaccina con crudo, rucola, pomodorini, burrata</div></div><div class="m-price">&#8364; 8,00</div></div>
      </div>
    </div>
    <div class="m-cat">
      <h3 class="m-cat-title">Calzoni e Speciali</h3>
      <div class="m-grid">
        <div class="m-item"><div><div class="m-name">Calzone Classico</div><div class="m-desc">Pomodoro, mozzarella, prosciutto cotto</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Calzone Bomba</div><div class="m-desc">Pomodoro, mozzarella, salamino, 'nduja</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Calzone Farcito</div><div class="m-desc">Mozzarella, prosciutto cotto, funghi, wurstel, carciofi</div></div><div class="m-price">&#8364; 10,00</div></div>
        <div class="m-item"><div><div class="m-name">Pizza Coperta</div><div class="m-desc">Pomodoro, mozzarella, melanzane, scamorza, olive</div></div><div class="m-price">&#8364; 9,00</div></div>
      </div>
    </div>
  </div>

  <!-- ITALIANA PANEL -->
  <div class="m-panel" id="tab-italiana">
    <div class="m-cat">
      <h3 class="m-cat-title">Primi Piatti</h3>
      <div class="m-grid">
        <div class="m-item"><div><div class="m-name">Linguine all'Astice (x2)</div></div><div class="m-price">&#8364; 50,00</div></div>
        <div class="m-item"><div><div class="m-name">Spaghetti allo Scoglio</div></div><div class="m-price">&#8364; 12,00</div></div>
        <div class="m-item"><div><div class="m-name">Spaghetti agli Scampi</div></div><div class="m-price">&#8364; 15,00</div></div>
        <div class="m-item"><div><div class="m-name">Spaghetti alle Vongole Veraci</div></div><div class="m-price">&#8364; 10,00</div></div>
        <div class="m-item"><div><div class="m-name">Penne al Salmone</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Tagliatelle con Funghi Porcini e Speck</div></div><div class="m-price">&#8364; 10,00</div></div>
        <div class="m-item"><div><div class="m-name">Risotto alla Pescatora</div></div><div class="m-price">&#8364; 12,00</div></div>
        <div class="m-item"><div><div class="m-name">Risotto con Funghi Porcini</div></div><div class="m-price">&#8364; 10,00</div></div>
        <div class="m-item"><div><div class="m-name">Risotto di Seppia Nera</div></div><div class="m-price">&#8364; 10,00</div></div>
        <div class="m-item"><div><div class="m-name">Pasta al Ragu Bolognese</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Gnocchi con Zucchine e Gamberi</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Tagliolini con Zucchine e Gamberi</div></div><div class="m-price">&#8364; 9,00</div></div>
      </div>
    </div>
    <div class="m-cat">
      <h3 class="m-cat-title">Secondi Piatti</h3>
      <div class="m-grid">
        <div class="m-item"><div><div class="m-name">Grigliata Mista di Pesce</div></div><div class="m-price">&#8364; 15,00</div></div>
        <div class="m-item"><div><div class="m-name">Frittura Mista di Pesce</div></div><div class="m-price">&#8364; 15,00</div></div>
        <div class="m-item"><div><div class="m-name">Scampi e Gamberi alla Griglia</div></div><div class="m-price">&#8364; 18,00</div></div>
        <div class="m-item"><div><div class="m-name">Orata / Branzino alla Griglia</div><div class="m-desc">400–600g</div></div><div class="m-price">&#8364; 20,00</div></div>
        <div class="m-item"><div><div class="m-name">Branzino in Crosta di Sale</div></div><div class="m-price">&#8364; 20,00</div></div>
        <div class="m-item"><div><div class="m-name">Branzino al Forno</div></div><div class="m-price">&#8364; 25,00</div></div>
        <div class="m-item"><div><div class="m-name">Rombo al Forno</div></div><div class="m-price">&#8364; 35,00</div></div>
        <div class="m-item"><div><div class="m-name">Bistecca alla Fiorentina</div></div><div class="m-price">&#8364; 35,00</div></div>
        <div class="m-item"><div><div class="m-name">Costata di Manzo alla Griglia</div></div><div class="m-price">&#8364; 35,00</div></div>
        <div class="m-item"><div><div class="m-name">Scaloppine di Pollo ai Funghi Porcini</div></div><div class="m-price">&#8364; 12,00</div></div>
        <div class="m-item"><div><div class="m-name">Grigliata Mista di Carne</div></div><div class="m-price">&#8364; 15,00</div></div>
        <div class="m-item"><div><div class="m-name">Tagliata di Manzo con Rucola e Grana</div></div><div class="m-price">&#8364; 12,00</div></div>
        <div class="m-item"><div><div class="m-name">Tagliata di Manzo con Funghi Porcini</div></div><div class="m-price">&#8364; 12,00</div></div>
      </div>
    </div>
  </div>

  <!-- CINESE PANEL -->
  <div class="m-panel" id="tab-cinese">
    <div class="m-cat">
      <h3 class="m-cat-title">Antipasti e Zuppe</h3>
      <div class="m-grid">
        <div class="m-item"><div><div class="m-name">Involtini Primavera</div><div class="m-desc">1 pezzo</div></div><div class="m-price">&#8364; 2,00</div></div>
        <div class="m-item"><div><div class="m-name">Nuvolette di Gamberi</div></div><div class="m-price">&#8364; 4,00</div></div>
        <div class="m-item"><div><div class="m-name">Wakame</div><div class="m-desc">Insalata di alghe</div></div><div class="m-price">&#8364; 5,00</div></div>
        <div class="m-item"><div><div class="m-name">Zuppa Pollo e Mais</div></div><div class="m-price">&#8364; 5,00</div></div>
        <div class="m-item"><div><div class="m-name">Zuppa Asparagi e Granchio</div></div><div class="m-price">&#8364; 5,00</div></div>
        <div class="m-item"><div><div class="m-name">Zuppa Agrodolce Piccante</div></div><div class="m-price">&#8364; 5,00</div></div>
        <div class="m-item"><div><div class="m-name">Zuppa Pomodoro e Uova</div></div><div class="m-price">&#8364; 5,00</div></div>
        <div class="m-item"><div><div class="m-name">Ravioli al Vapore (6pz)</div></div><div class="m-price">&#8364; 5,00</div></div>
        <div class="m-item"><div><div class="m-name">Ravioli alla Piastra (6pz)</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Ravioli di Gamberi (6pz)</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Shaomai (6pz)</div></div><div class="m-price">&#8364; 6,00</div></div>
      </div>
    </div>
    <div class="m-cat">
      <h3 class="m-cat-title">Riso e Spaghetti</h3>
      <div class="m-grid">
        <div class="m-item"><div><div class="m-name">Spaghetti di Riso/Soia con Verdure</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Spaghetti di Riso/Soia con Gamberetti</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Spaghetti di Riso/Soia con Manzo</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Spaghetti di Riso/Soia con Frutti di Mare</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Riso alla Cantonese</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Riso con Gamberetti</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Riso con Frutti di Mare</div></div><div class="m-price">&#8364; 7,00</div></div>
        <div class="m-item"><div><div class="m-name">Riso con Carne Mista</div></div><div class="m-price">&#8364; 7,00</div></div>
      </div>
    </div>
    <div class="m-cat">
      <h3 class="m-cat-title">Secondi Cinesi</h3>
      <div class="m-grid">
        <div class="m-item"><div><div class="m-name">Manzo con Bambu e Funghi</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Manzo Saltato con Patate</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Manzo Saltato con Peperoni</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Manzo Piccante</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Manzo sulla Piastra</div></div><div class="m-price">&#8364; 10,00</div></div>
        <div class="m-item"><div><div class="m-name">Pollo con Bambu e Funghi</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pollo Piccante</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pollo Saltato con Patate</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pollo al Limone</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pollo con Mandorle</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Ali di Pollo Fritto</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Pollo sulla Piastra</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Costolette di Maiale in Agrodolce</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Costolette Fritte</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Maiale Sfilacciato al Sapore di Pesce</div></div><div class="m-price">&#8364; 8,00</div></div>
        <div class="m-item"><div><div class="m-name">Gamberetti con Bambu e Funghi</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Gamberetti con Mandorle</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Gamberetti al Sale e Pepe</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Gamberetti Saltati con Asparagi</div></div><div class="m-price">&#8364; 9,00</div></div>
        <div class="m-item"><div><div class="m-name">Gamberetti sulla Piastra</div></div><div class="m-price">&#8364; 10,00</div></div>
        <div class="m-item"><div><div class="m-name">Frutti di Mare Misti sulla Piastra</div></div><div class="m-price">&#8364; 12,00</div></div>
        <div class="m-item"><div><div class="m-name">Calamari sulla Piastra</div></div><div class="m-price">&#8364; 12,00</div></div>
        <div class="m-item"><div><div class="m-name">Tofu Piccante (Mapo Tofu)</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Tofu Brasato</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Bambu e Funghi Saltati</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Patate Grattugiate Agrodolci</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Germogli di Soia Saltati</div></div><div class="m-price">&#8364; 6,00</div></div>
        <div class="m-item"><div><div class="m-name">Fagiolini Croccanti</div></div><div class="m-price">&#8364; 6,00</div></div>
      </div>
    </div>
  </div>

  <!-- PRANZO PANEL -->
  <div class="m-panel" id="tab-pranzo">
    <div style="text-align:center;margin-bottom:36px">
      <div style="display:inline-block;background:var(--rosso);color:var(--bianco);padding:16px 40px;border-radius:2px">
        <div style="font-size:.58rem;letter-spacing:3px;text-transform:uppercase;margin-bottom:4px" data-i18n="pranzo_tag">Menu Completo del Giorno</div>
        <div style="font-family:'Playfair Display',serif;font-size:2.3rem;font-weight:900">&#8364; 10,00</div>
        <div style="font-size:.65rem;opacity:.8;margin-top:2px" data-i18n="pranzo_includes">Primo + Secondo + Contorno + Acqua</div>
      </div>
    </div>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:36px;max-width:860px;margin:0 auto">
      <div class="m-cat"><h3 class="m-cat-title">Primi</h3>
        <div class="m-item"><div><div class="m-name">Risotto con Carciofi</div></div></div>
        <div class="m-item"><div><div class="m-name">Spaghetti con Cozze</div></div></div>
        <div class="m-item"><div><div class="m-name">Trofie con Zucchine e Salsiccia</div></div></div>
        <div class="m-item"><div><div class="m-name">Farfalle con Panna e Prosciutto</div></div></div>
      </div>
      <div class="m-cat"><h3 class="m-cat-title">Secondi</h3>
        <div class="m-item"><div><div class="m-name">Braciola alla Griglia</div></div></div>
        <div class="m-item"><div><div class="m-name">Lampredotto con Salsa Verde</div></div></div>
        <div class="m-item"><div><div class="m-name">Cordon Bleu Fritto</div></div></div>
        <div class="m-item"><div><div class="m-name">Salmone alla Griglia</div></div></div>
      </div>
      <div class="m-cat"><h3 class="m-cat-title">Contorni</h3>
        <div class="m-item"><div><div class="m-name">Spinaci con Burro</div></div></div>
        <div class="m-item"><div><div class="m-name">Patatine Fritte</div></div></div>
        <div class="m-item"><div><div class="m-name">Peperoni alla Griglia</div></div></div>
      </div>
    </div>
  </div>
</section>

<!-- COCKTAILS -->
<section id="cocktails">
  <div class="ey reveal" data-i18n="cock_eyebrow">Il Nostro Bar</div>
  <h2 class="sec-title reveal" data-i18n="cock_title">Cocktail <em>&amp; Drink</em></h2>
  <div class="ck-layout">
    <div class="ck-img reveal">
      <img src="{I_COCKTAIL}" alt="Cocktail Rosso Fuoco">
      <div class="ck-img-ov"></div>
      <div class="ck-badge"><span class="num">6&#8364;</span><span class="lbl">ogni<br>cocktail</span></div>
    </div>
    <div class="reveal">
      <p class="ck-desc" data-i18n="cock_desc">Tutti i nostri cocktail sono preparati con cura dal nostro bartender. Classici internazionali per accompagnare la tua serata.</p>
      <div class="ck-list">
        <div class="ck-item"><span class="ck-name">Aperol Spritz</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Gin Tonic</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Gin Lemon</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Vodka Lemon</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Vodka Red Bull</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Americano</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Negroni</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Mojito</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Cuba Libre</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Margarita</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">High Ball</span><span class="ck-price">&#8364; 6</span></div>
        <div class="ck-item"><span class="ck-name">Whiskey Coke</span><span class="ck-price">&#8364; 6</span></div>
      </div>
    </div>
  </div>
</section>

<!-- KARAOKE -->
<section id="karaoke">
  <div class="kar-layout">
    <div class="kar-text reveal">
      <div class="ey" data-i18n="kar_eyebrow">Entertainment</div>
      <h2 class="sec-title" data-i18n="kar_title">Karaoke <em>Incluso</em></h2>
      <p class="sec-body" data-i18n="kar_body">Da Rosso Fuoco il divertimento e parte del menu. Il nostro karaoke e disponibile ogni sera senza costi aggiuntivi — canta i tuoi brani preferiti in italiano, inglese, cinese e molto altro.</p>
      <div class="kar-feats">
        <div class="kar-feat"><div class="kar-feat-title" data-i18n="kar_f1_t">Maxischermo LED</div><div class="kar-feat-desc" data-i18n="kar_f1_d">Grande schermo ad alta definizione per un'esperienza immersiva</div></div>
        <div class="kar-feat"><div class="kar-feat-title" data-i18n="kar_f2_t">Migliaia di Canzoni</div><div class="kar-feat-desc" data-i18n="kar_f2_d">Repertorio in italiano, inglese, cinese e non solo</div></div>
        <div class="kar-feat"><div class="kar-feat-title" data-i18n="kar_f3_t">Ogni Sera</div><div class="kar-feat-desc" data-i18n="kar_f3_d">Aperto tutti i giorni dalle 11:00 a mezzanotte</div></div>
        <div class="kar-feat"><div class="kar-feat-title" data-i18n="kar_f4_t">Senza Costi Extra</div><div class="kar-feat-desc" data-i18n="kar_f4_d">Il karaoke e completamente gratuito per tutti gli ospiti</div></div>
      </div>
    </div>
    <div class="kar-img reveal">
      <img src="{I_KARAOKE}" alt="Sala Karaoke Rosso Fuoco">
      <div class="kar-img-ov"></div>
    </div>
  </div>
</section>

<!-- GALLERY -->
<section id="gallery">
  <div class="gal-hd">
    <div>
      <div class="ey" data-i18n="gal_eyebrow">I Nostri Piatti</div>
      <h2 class="sec-title" data-i18n="gal_title">La <em>Galleria</em></h2>
    </div>
  </div>
  <div class="gal-grid reveal">
    <div class="gal-item"><img src="{I_OVEN}" alt="Forno a legna"><div class="gal-ov"><span class="gal-ov-icon">&#128293;</span></div></div>
    <div class="gal-item"><img src="{I_PIZZA}" alt="Pizza Frutti di Mare"><div class="gal-ov"><span class="gal-ov-icon">&#127829;</span></div></div>
    <div class="gal-item"><img src="{I_DESSERT}" alt="Dessert"><div class="gal-ov"><span class="gal-ov-icon">&#127856;</span></div></div>
    <div class="gal-item"><img src="{I_BEEF}" alt="Manzo con Patate"><div class="gal-ov"><span class="gal-ov-icon">&#129385;</span></div></div>
    <div class="gal-item"><img src="{I_COCKTAIL}" alt="Cocktail"><div class="gal-ov"><span class="gal-ov-icon">&#127864;</span></div></div>
  </div>
</section>

<!-- REVIEWS -->
<section id="reviews">
  <div class="rev-hd">
    <div class="ey" data-i18n="rev_eyebrow">Cosa Dicono di Noi</div>
    <h2 class="sec-title" data-i18n="rev_title">Le <em>Recensioni</em></h2>
  </div>
  <div class="rev-grid">
    <div class="rev-card reveal">
      <div class="rev-qmark">"</div>
      <p class="rev-text">Le pizze sono davvero fantastiche. Mi ha sorpreso moltissimo — qualita eccezionale a un prezzo onesto.</p>
      <div class="rev-foot"><div><div class="rev-author">Xiadan Z.</div><div class="rev-date">4 mesi fa · 3–4 persone</div></div><div class="rev-stars"><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span></div></div>
      <div class="rev-scores"><div class="rev-score">Cucina <strong>5/5</strong></div><div class="rev-score">Servizio <strong>5/5</strong></div><div class="rev-score">Atmosfera <strong>5/5</strong></div></div>
    </div>
    <div class="rev-card reveal">
      <div class="rev-qmark">"</div>
      <p class="rev-text">Menu fisso a 10 euro a pranzo, buonissimo. Pasta ben cotta, frittura leggera e croccante. Cucina cinese ottima — involtini e ravioli al vapore eccellenti. Ambiente luminoso e pulito, personale gentile. Da provare!</p>
      <div class="rev-foot"><div><div class="rev-author">Barbara P. · Local Guide</div><div class="rev-date">5 mesi fa</div></div><div class="rev-stars"><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span><span>&#9734;</span></div></div>
      <div class="rev-scores"><div class="rev-score">Cucina <strong>4/5</strong></div><div class="rev-score">Servizio <strong>5/5</strong></div><div class="rev-score">Atmosfera <strong>4/5</strong></div></div>
    </div>
    <div class="rev-card reveal">
      <div class="rev-qmark">"</div>
      <p class="rev-text">Ottimo ristorante con cucina italiana, pizza e menu cinese. Ambiente curato con bella sezione karaoke. Personale italiano e cinese molto professionale. Mi ha colpito la fusione fra le due culture. Bravi!</p>
      <div class="rev-foot"><div><div class="rev-author">Andrea G.</div><div class="rev-date">2 mesi fa</div></div><div class="rev-stars"><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span><span>&#9733;</span></div></div>
      <div class="rev-scores"><div class="rev-score">Cucina <strong>5/5</strong></div><div class="rev-score">Servizio <strong>5/5</strong></div><div class="rev-score">Atmosfera <strong>5/5</strong></div></div>
    </div>
  </div>
</section>

<!-- BOOKING -->
<section id="book">
  <div class="book-layout">
    <div class="reveal">
      <div class="ey" data-i18n="book_eyebrow">Riserva il tuo Tavolo</div>
      <h2 class="sec-title" data-i18n="book_title">Prenota <em>Online</em></h2>
      <p class="sec-body" data-i18n="book_desc">Prenota il tuo tavolo comodamente online. Puoi anche chiamarci direttamente!</p>
      <div class="book-details">
        <div class="book-det">
          <div class="book-icon">&#128205;</div>
          <div class="book-det-text"><strong data-i18n="book_addr">Indirizzo</strong><span>Via Primo Settembre 27/A<br>50145 Peretola, Firenze FI</span></div>
        </div>
        <div class="book-det">
          <div class="book-icon">&#128222;</div>
          <div class="book-det-text"><strong data-i18n="book_tel">Telefono</strong><span>+39 055 936 1547<br>+39 379 249 6490</span></div>
        </div>
        <div class="book-det">
          <div class="book-icon">&#128336;</div>
          <div class="book-det-text"><strong data-i18n="book_hours">Orari</strong>
            <table class="hr-table">
              <tr><td data-i18n="day_mon">Lunedi</td><td>11:00 – 00:00</td></tr>
              <tr><td data-i18n="day_tue">Martedi</td><td>11:00 – 00:00</td></tr>
              <tr><td data-i18n="day_wed">Mercoledi</td><td>11:00 – 00:00</td></tr>
              <tr><td data-i18n="day_thu">Giovedi</td><td>11:00 – 00:00</td></tr>
              <tr><td data-i18n="day_fri">Venerdi</td><td>11:00 – 00:00</td></tr>
              <tr><td data-i18n="day_sat">Sabato</td><td>11:00 – 00:00</td></tr>
              <tr><td data-i18n="day_sun">Domenica</td><td>11:00 – 00:00</td></tr>
            </table>
          </div>
        </div>
      </div>
    </div>
    <div class="book-frame reveal">
      <div class="book-frame-hd">
        <h3 data-i18n="book_frame_title">Prenota il Tuo Tavolo</h3>
        <p data-i18n="book_frame_sub">Sistema sicuro powered by ResOS</p>
      </div>
      <div class="book-widget">
        <!-- resOS Booking widget v3 script START -->
        <a class="resos-booking-widget" href="https://ristorante-rosso-fuoco-eralis.resos.com/booking" data-lang="it" data-restaurant-id="nHeGhL7cpXvuWiD7v" data-domain="ristorante-rosso-fuoco-eralis.resos.com">Prenota un tavolo</a>
        <div id="resos-booking-script-3" style="text-align:center;opacity:0.5;font-size:68%;margin-top:6px;">
          <a target="_blank" rel="noopener" href="https://resos.com/?utm_source=restaurantsite&utm_medium=bookingwidget">Restaurant booking system by resOS</a>
        </div>
        <script type="text/javascript">(function(){{const scr=document.createElement("script");scr.src="https://ristorante-rosso-fuoco-eralis.resos.com/embed/booking/widget.js?ts="+new Date().getTime();document.getElementById("resos-booking-script-3").appendChild(scr);}})();</script>
        <!-- resOS Booking widget v3 script END -->
      </div>
    </div>
  </div>
</section>

<!-- FOOTER -->
<footer>
  <div class="foot-grid">
    <div>
      <div class="foot-logo">Rosso <span>Fuoco</span></div>
      <p class="foot-desc" data-i18n="footer_desc">Ristorante Pizzeria nel cuore di Peretola, Firenze. Pizza, cucina italiana, cinese e karaoke ogni sera.</p>
      <div class="soc-links">
        <a href="#" class="soc-link" aria-label="Facebook">f</a>
        <a href="#" class="soc-link" aria-label="Instagram">&#x1F4F7;</a>
        <a href="#" class="soc-link" aria-label="TripAdvisor">T</a>
      </div>
    </div>
    <div>
      <div class="foot-col-title" data-i18n="footer_nav">Navigazione</div>
      <ul class="foot-links">
        <li><a href="#about" data-i18n="nav_about">Chi Siamo</a></li>
        <li><a href="#menu" data-i18n="nav_menu">Menu</a></li>
        <li><a href="#cocktails" data-i18n="nav_cocktails">Cocktail</a></li>
        <li><a href="#karaoke" data-i18n="nav_karaoke">Karaoke</a></li>
        <li><a href="#gallery" data-i18n="nav_gallery">Galleria</a></li>
        <li><a href="#reviews" data-i18n="nav_reviews">Recensioni</a></li>
        <li><a href="#book" data-i18n="nav_book">Prenota</a></li>
      </ul>
    </div>
    <div>
      <div class="foot-col-title" data-i18n="footer_cuisine">Le Nostre Cucine</div>
      <ul class="foot-links">
        <li><a href="#menu">Pizza</a></li>
        <li><a href="#menu" data-i18n="footer_italiana">Cucina Italiana</a></li>
        <li><a href="#menu" data-i18n="footer_cinese">Cucina Cinese</a></li>
        <li><a href="#menu" data-i18n="footer_pranzo">Menu Pranzo 10&#8364;</a></li>
        <li><a href="#cocktails" data-i18n="footer_bar">Bar &amp; Cocktail</a></li>
        <li><a href="#karaoke" data-i18n="footer_karaoke">Karaoke</a></li>
      </ul>
    </div>
    <div>
      <div class="foot-col-title" data-i18n="footer_contacts">Contatti</div>
      <div class="foot-ci"><span>&#128205;</span><span>Via Primo Settembre 27/A<br>50145 Peretola, Firenze</span></div>
      <div class="foot-ci"><span>&#128222;</span><span>+39 055 936 1547</span></div>
      <div class="foot-ci"><span>&#128241;</span><span>+39 379 249 6490</span></div>
      <div class="foot-ci"><span>&#128336;</span><span data-i18n="strip_hours_val">Tutti i giorni 11:00 - 00:00</span></div>
    </div>
  </div>
  <div class="foot-bot">
    <p>&#169; 2025 Rosso Fuoco – Ristorante Pizzeria. <span data-i18n="footer_rights">Tutti i diritti riservati.</span></p>
    <p>Made with &#10084;&#65039; in Firenze</p>
  </div>
</footer>

<script>
{JS_TRANSLATIONS}

var currentLang = "it";

function setLang(lang) {{
  currentLang = lang;
  var t = i18n[lang];
  if (!t) return;
  document.querySelectorAll("[data-i18n]").forEach(function(el) {{
    var key = el.getAttribute("data-i18n");
    if (t[key] !== undefined) {{
      el.innerHTML = t[key];
    }}
  }});
  document.querySelectorAll(".lang-btn").forEach(function(b) {{
    var txt = b.textContent.trim();
    b.classList.toggle("active", txt === lang.toUpperCase() || (lang === "zh" && txt === "中文"));
  }});
  // Update ResOS widget lang
  var widget = document.querySelector(".resos-booking-widget");
  if (widget) {{
    var wlabels = {{it:"Prenota un tavolo", en:"Book a table", fr:"Réserver une table", zh:"预订餐桌"}};
    widget.setAttribute("data-lang", lang === "zh" ? "en" : lang);
    widget.textContent = wlabels[lang] || wlabels["it"];
  }}
}}

// NAV SCROLL
var navbar = document.getElementById("navbar");
window.addEventListener("scroll", function() {{
  navbar.classList.toggle("scrolled", window.scrollY > 50);
}});

// HAMBURGER
var hbg = document.getElementById("hbg");
var mobMenu = document.getElementById("mobMenu");
var mobClose = document.getElementById("mobClose");
hbg.addEventListener("click", function() {{ mobMenu.classList.add("open"); }});
mobClose.addEventListener("click", function() {{ mobMenu.classList.remove("open"); }});
document.querySelectorAll(".mob-link").forEach(function(l) {{
  l.addEventListener("click", function() {{ mobMenu.classList.remove("open"); }});
}});

// MENU TABS
document.querySelectorAll(".m-tab").forEach(function(tab) {{
  tab.addEventListener("click", function() {{
    document.querySelectorAll(".m-tab").forEach(function(t) {{ t.classList.remove("active"); }});
    document.querySelectorAll(".m-panel").forEach(function(p) {{ p.classList.remove("active"); }});
    tab.classList.add("active");
    var panel = document.getElementById("tab-" + tab.getAttribute("data-tab"));
    if (panel) panel.classList.add("active");
  }});
}});

// SCROLL REVEAL
var observer = new IntersectionObserver(function(entries) {{
  entries.forEach(function(e) {{ if (e.isIntersecting) e.target.classList.add("visible"); }});
}}, {{ threshold: 0.08 }});
document.querySelectorAll(".reveal").forEach(function(el) {{ observer.observe(el); }});
</script>
</body>
</html>"""

with open("/mnt/user-data/outputs/rosso-fuoco.html", "w", encoding="utf-8") as f:
    f.write(HTML)

size = len(HTML)
print(f"Done. File size: {size//1024} KB")
PYEOF

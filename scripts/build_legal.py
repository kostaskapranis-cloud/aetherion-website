"""Build /privacy/ and /terms/ (English + Greek on one page). Run: python3 scripts/build_legal.py"""
import os, html

COMPANY = "Konstantinos Kapranis E.E."
SEAT_EN = "Anatolikis Thrakis, 68131 Alexandroupoli, Greece"
SEAT_EL = "Ανατολικής Θράκης, 68131 Αλεξανδρούπολη"
PROP_EN = "Thrakis & Thermopylon (corner), Nea Chili, 68100 Alexandroupoli, Greece"
PROP_EL = "Θράκης & Θερμοπυλών (γωνία), Νέα Χηλή, 68100 Αλεξανδρούπολη"
GEMI, VAT, AMA = "176450838000", "EL802443423", "00003677107 · 00003759036"
EMAIL, PHONE = "kostaskapranis@gmail.com", "+30 693 663 5119"
UPDATED_EN, UPDATED_EL = "2 December 2026", "2 Δεκεμβρίου 2026"

WHO_EN = f"""<p>Aetherion Urban Elegance is managed by <b>{COMPANY}</b>, a limited partnership registered in Greece.</p>
<ul><li>Registered office: {SEAT_EN}</li><li>General Commercial Registry (ΓΕΜΗ) no. {GEMI} · VAT no. {VAT}</li>
<li>Property: {html.escape(PROP_EN)} · Property registry no. (AMA) {AMA}</li>
<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a> · Phone / WhatsApp: {PHONE}</li></ul>"""
WHO_EL = f"""<p>Το Aetherion Urban Elegance το διαχειρίζεται η <b>{COMPANY}</b> (ετερόρρυθμη εταιρεία).</p>
<ul><li>Έδρα: {SEAT_EL}</li><li>Αρ. ΓΕΜΗ (Γενικό Εμπορικό Μητρώο) {GEMI} · ΑΦΜ (Αριθμός Φορολογικού Μητρώου) {VAT[2:]}</li>
<li>Κατάλυμα: {html.escape(PROP_EL)} · ΑΜΑ (Αριθμός Μητρώου Ακινήτου) {AMA}</li>
<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a> · Τηλέφωνο / WhatsApp: {PHONE}</li></ul>"""

PRIVACY_EN = f"""<p class="upd">Last updated: {UPDATED_EN}</p>
<p>This notice explains what personal information we collect when you visit our website, send us a booking request or stay with us, why we use it and what your rights are.</p>
<h2>Who is responsible for your data</h2>{WHO_EN}
<h2>What we collect</h2>
<ul><li><b>Booking requests</b>: your name, email or phone, dates, number of guests, room and any message you send us through the form, WhatsApp or email.</li>
<li><b>Stay details</b>: the information needed to host you and the details Greek law requires us to declare to the tax authorities for each stay.</li>
<li><b>Payment records</b>: amount, date and method of payment.</li>
<li><b>Technical data</b>: our hosting provider records basic technical information such as IP address and browser type, for security.</li></ul>
<h2>Why we use it and on what legal basis</h2>
<ul><li>To answer your request, take your booking and host you: <i>performance of a contract</i> (Article 6(1)(b) GDPR).</li>
<li>To meet tax and accounting obligations, including short-stay declarations: <i>legal obligation</i> (Article 6(1)(c) GDPR).</li>
<li>To keep the website secure: our <i>legitimate interest</i> (Article 6(1)(f) GDPR).</li></ul>
<h2>Who we share it with</h2>
<p>We never sell your data. We share it only as far as needed with:</p>
<ul><li>FormSubmit (formsubmit.co), which forwards booking requests from our website form to our email</li>
<li>GitHub Pages (website hosting) and Google (our email)</li><li>WhatsApp / Meta, if you contact us on WhatsApp</li>
<li>Booking.com, if you booked through it (its own privacy policy also applies)</li>
<li>Our accountant and the Greek tax authorities (ΑΑΔΕ), where the law requires</li></ul>
<p>Some of these providers are based in, or use servers in, the United States. In those cases the transfer is protected by the EU–US Data Privacy Framework or the European Commission's standard contractual clauses.</p>
<h2>How long we keep it</h2>
<ul><li>Booking requests and messages: up to 2 years.</li><li>Stay and accounting records: for as long as Greek tax law requires.</li></ul>
<h2>Cookies</h2>
<p>This website does not use cookies, analytics or advertising trackers, and our fonts are served from our own website. Your browser only remembers the language you choose, so the site opens in that language next time.</p>
<h2>Your rights</h2>
<p>You can ask us at any time to see, correct or delete your personal data, limit or object to how we use it, or receive a copy of it. Email <a href="mailto:{EMAIL}">{EMAIL}</a>. You can also complain to the Hellenic Data Protection Authority (<a href="https://www.dpa.gr">www.dpa.gr</a>).</p>"""

PRIVACY_EL = f"""<p class="upd">Τελευταία ενημέρωση: {UPDATED_EL}</p>
<p>Σε αυτή τη σελίδα εξηγούμε ποια προσωπικά δεδομένα συλλέγουμε όταν επισκέπτεστε την ιστοσελίδα μας, μας στέλνετε αίτημα κράτησης ή διαμένετε σε εμάς, γιατί τα χρησιμοποιούμε και ποια είναι τα δικαιώματά σας.</p>
<h2>Υπεύθυνος επεξεργασίας</h2>{WHO_EL}
<h2>Ποια δεδομένα συλλέγουμε</h2>
<ul><li><b>Αιτήματα κράτησης</b>: ονοματεπώνυμο, email ή τηλέφωνο, ημερομηνίες, αριθμός ατόμων, δωμάτιο και ό,τι μας γράψετε μέσω της φόρμας, του WhatsApp ή του email.</li>
<li><b>Στοιχεία διαμονής</b>: όσα χρειάζονται για να σας φιλοξενήσουμε και όσα ο νόμος απαιτεί να δηλώνουμε στη φορολογική διοίκηση για κάθε διαμονή.</li>
<li><b>Στοιχεία πληρωμής</b>: ποσό, ημερομηνία και τρόπος πληρωμής.</li>
<li><b>Τεχνικά δεδομένα</b>: ο πάροχος φιλοξενίας της ιστοσελίδας καταγράφει βασικά τεχνικά στοιχεία, όπως διεύθυνση IP και πρόγραμμα περιήγησης, για λόγους ασφαλείας.</li></ul>
<h2>Γιατί τα χρησιμοποιούμε και με ποια νομική βάση</h2>
<ul><li>Για να απαντήσουμε στο αίτημά σας, να κάνουμε την κράτηση και να σας φιλοξενήσουμε: <i>εκτέλεση σύμβασης</i> (άρθρο 6 παρ. 1 β ΓΚΠΔ (Γενικός Κανονισμός Προστασίας Δεδομένων)).</li>
<li>Για τις φορολογικές και λογιστικές μας υποχρεώσεις, όπως οι δηλώσεις βραχυχρόνιας διαμονής: <i>νομική υποχρέωση</i> (άρθρο 6 παρ. 1 γ ΓΚΠΔ).</li>
<li>Για την ασφάλεια της ιστοσελίδας: <i>έννομο συμφέρον</i> (άρθρο 6 παρ. 1 στ ΓΚΠΔ).</li></ul>
<h2>Με ποιους τα μοιραζόμαστε</h2>
<p>Δεν πουλάμε ποτέ τα δεδομένα σας. Τα μοιραζόμαστε μόνο όσο χρειάζεται με:</p>
<ul><li>τη FormSubmit (formsubmit.co), που προωθεί τα αιτήματα της φόρμας στο email μας</li>
<li>το GitHub Pages (φιλοξενία ιστοσελίδας) και τη Google (email)</li><li>το WhatsApp / Meta, αν επικοινωνήσετε μαζί μας μέσω WhatsApp</li>
<li>τη Booking.com, αν κάνατε κράτηση εκεί (ισχύει και η δική της πολιτική απορρήτου)</li>
<li>τον λογιστή μας και την ΑΑΔΕ (Ανεξάρτητη Αρχή Δημοσίων Εσόδων), όπου το απαιτεί ο νόμος</li></ul>
<p>Ορισμένοι από αυτούς τους παρόχους βρίσκονται ή χρησιμοποιούν διακομιστές στις ΗΠΑ. Σε αυτές τις περιπτώσεις η διαβίβαση προστατεύεται από το Πλαίσιο Προστασίας Δεδομένων ΕΕ–ΗΠΑ ή από τυποποιημένες συμβατικές ρήτρες της Ευρωπαϊκής Επιτροπής.</p>
<h2>Για πόσο τα κρατάμε</h2>
<ul><li>Αιτήματα κράτησης και μηνύματα: έως 2 χρόνια.</li><li>Στοιχεία διαμονών και λογιστικά αρχεία: για όσο απαιτεί η φορολογική νομοθεσία.</li></ul>
<h2>Cookies</h2>
<p>Η ιστοσελίδα δεν χρησιμοποιεί cookies, εργαλεία στατιστικών ή διαφήμισης, και οι γραμματοσειρές φορτώνονται από τη δική μας ιστοσελίδα. Ο περιηγητής σας θυμάται μόνο τη γλώσσα που επιλέξατε, ώστε η σελίδα να ανοίγει στη γλώσσα σας.</p>
<h2>Τα δικαιώματά σας</h2>
<p>Μπορείτε οποιαδήποτε στιγμή να ζητήσετε πρόσβαση, διόρθωση ή διαγραφή των δεδομένων σας, περιορισμό ή αντίρρηση στην επεξεργασία, ή αντίγραφό τους, στο <a href="mailto:{EMAIL}">{EMAIL}</a>. Έχετε επίσης δικαίωμα καταγγελίας στην ΑΠΔΠΧ (Αρχή Προστασίας Δεδομένων Προσωπικού Χαρακτήρα, <a href="https://www.dpa.gr">www.dpa.gr</a>).</p>"""

RULES_EN = [("Check-in", "Self check-in from 15:00 · no front desk, we send you the details before arrival"), ("Check-out", "Until 11:00"), ("Children", "Welcome at any age · 13+ charged as adults"), ("Cots", "Free for ages 0–3, on request · no extra beds"), ("Pets", "Not allowed"), ("Smoking", "Non-smoking throughout"), ("Parties", "No parties or events"), ("Quiet hours", "23:00 – 07:00")]
RULES_EL = [("Άφιξη", "Αυτόνομο check-in από τις 15:00 · χωρίς ρεσεψιόν, σας στέλνουμε τις οδηγίες πριν φτάσετε"), ("Αναχώρηση", "Έως τις 11:00"), ("Παιδιά", "Ευπρόσδεκτα όλων των ηλικιών · από 13 ετών χρεώνονται ως ενήλικες"), ("Βρεφική κούνια", "Δωρεάν για 0–3 ετών, κατόπιν αιτήματος · χωρίς έξτρα κρεβάτια"), ("Κατοικίδια", "Δεν επιτρέπονται"), ("Κάπνισμα", "Απαγορεύεται σε όλους τους χώρους"), ("Πάρτι", "Δεν επιτρέπονται πάρτι ή εκδηλώσεις"), ("Ώρες κοινής ησυχίας", "23:00 – 07:00")]
rl = lambda r: "<ul>" + "".join(f"<li><b>{a}</b>: {b}</li>" for a, b in r) + "</ul>"

TERMS_EN = f"""<p class="upd">Last updated: {UPDATED_EN}</p>
<p>These terms apply to stays booked directly with us through this website, WhatsApp or email. Bookings made on Booking.com follow Booking.com's terms.</p>
<h2>About us</h2>{WHO_EN}
<h2>Booking</h2>
<p>Send us your dates, number of guests and preferred room. We reply with availability and our price. Your booking is confirmed once we confirm it to you in writing by email or WhatsApp.</p>
<h2>Prices and payment</h2>
<ul><li>Prices are in euros. The price we confirm to you includes VAT; any other charge required by law is stated in our confirmation.</li>
<li>We agree the payment method and timing with you when we confirm your booking. Greek law limits cash payments to €500, so larger amounts are paid by card or bank transfer.</li></ul>
<h2>Cancellations</h2>
<ul><li>Direct bookings follow the same cancellation policy as our Booking.com listing for the same room and dates. We include the exact cancellation terms in our written confirmation.</li>
<li>The 14-day right of withdrawal for online and distance purchases does not apply to accommodation booked for specific dates (Article 16(l) of Directive 2011/83/EU).</li></ul>
<h2>House rules</h2>{rl(RULES_EN)}
<p>Rooms accommodate up to 3 adults or 4 guests (2 adults with 2 children). Please treat the apartment with care; damage beyond normal use may be charged.</p>
<h2>Questions and complaints</h2>
<p>If anything is not right, please tell us at <a href="mailto:{EMAIL}">{EMAIL}</a> and we will do our best to fix it. Consumers can also contact the Hellenic Consumer Ombudsman (<a href="https://www.synigoroskatanaloti.gr">www.synigoroskatanaloti.gr</a>). These terms are governed by Greek law.</p>"""

TERMS_EL = f"""<p class="upd">Τελευταία ενημέρωση: {UPDATED_EL}</p>
<p>Οι παρόντες όροι ισχύουν για διαμονές που κλείνονται απευθείας μαζί μας μέσω της ιστοσελίδας, του WhatsApp ή του email. Οι κρατήσεις μέσω Booking.com ακολουθούν τους όρους της Booking.com.</p>
<h2>Ποιοι είμαστε</h2>{WHO_EL}
<h2>Κράτηση</h2>
<p>Στείλτε μας ημερομηνίες, αριθμό ατόμων και το δωμάτιο που προτιμάτε. Σας απαντάμε με διαθεσιμότητα και τιμή. Η κράτηση επιβεβαιώνεται όταν σας την επιβεβαιώσουμε γραπτώς μέσω email ή WhatsApp.</p>
<h2>Τιμές και πληρωμή</h2>
<ul><li>Οι τιμές είναι σε ευρώ. Η τιμή που σας επιβεβαιώνουμε περιλαμβάνει ΦΠΑ (Φόρο Προστιθέμενης Αξίας)· κάθε άλλη επιβάρυνση που προβλέπει ο νόμος αναγράφεται στην επιβεβαίωση.</li>
<li>Τον τρόπο και τον χρόνο πληρωμής τον συμφωνούμε μαζί σας με την επιβεβαίωση της κράτησης. Ο νόμος περιορίζει τις πληρωμές με μετρητά στα 500 €, οπότε μεγαλύτερα ποσά εξοφλούνται με κάρτα ή τραπεζική μεταφορά.</li></ul>
<h2>Ακυρώσεις</h2>
<ul><li>Οι απευθείας κρατήσεις ακολουθούν την ίδια πολιτική ακύρωσης με την καταχώρισή μας στη Booking.com για το ίδιο δωμάτιο και τις ίδιες ημερομηνίες. Τους ακριβείς όρους ακύρωσης τους αναφέρουμε στη γραπτή επιβεβαίωση.</li>
<li>Το δικαίωμα υπαναχώρησης 14 ημερών για αγορές από απόσταση δεν ισχύει για καταλύματα που κλείνονται για συγκεκριμένες ημερομηνίες (άρθρο 16 στοιχ. ιβ της Οδηγίας 2011/83/ΕΕ).</li></ul>
<h2>Κανόνες του καταλύματος</h2>{rl(RULES_EL)}
<p>Τα δωμάτια φιλοξενούν έως 3 ενήλικες ή 4 άτομα (2 ενήλικες με 2 παιδιά). Παρακαλούμε να προσέχετε το διαμέρισμα· ζημιές πέρα από τη συνήθη χρήση μπορεί να χρεωθούν.</p>
<h2>Ερωτήσεις και παράπονα</h2>
<p>Αν κάτι δεν πάει καλά, πείτε μας στο <a href="mailto:{EMAIL}">{EMAIL}</a> και θα κάνουμε ό,τι μπορούμε. Οι καταναλωτές μπορούν επίσης να απευθυνθούν στον Συνήγορο του Καταναλωτή (<a href="https://www.synigoroskatanaloti.gr">www.synigoroskatanaloti.gr</a>). Οι όροι διέπονται από το ελληνικό δίκαιο.</p>"""


UPDATED_TR = "2 Aralık 2026"
WHO_TR = f"""<p>Aetherion Urban Elegance, Yunanistan'da kayıtlı bir komandit şirket olan <b>{COMPANY}</b> tarafından işletilmektedir.</p>
<ul><li>Merkez adresi: Anatolikis Thrakis, 68131 Dedeağaç, Yunanistan</li><li>Genel Ticaret Sicili (ΓΕΜΗ) no. {GEMI} · KDV no. {VAT}</li>
<li>Tesis: Thrakis &amp; Thermopylon (köşe), Nea Chili, 68100 Dedeağaç, Yunanistan · Mülk sicil no. (AMA) {AMA}</li>
<li>E-posta: <a href="mailto:{EMAIL}">{EMAIL}</a> · Telefon / WhatsApp: {PHONE}</li></ul>"""
RULES_TR = [("Giriş", "15:00'ten itibaren kendi kendine giriş · resepsiyon yok, bilgileri varışınızdan önce gönderiyoruz"), ("Çıkış", "11:00'e kadar"), ("Çocuklar", "Her yaşta hoş karşılanır · 13 yaş ve üzeri yetişkin ücretine tabidir"), ("Bebek yatağı", "0–3 yaş ücretsiz, talep üzerine · ilave yatak yok"), ("Evcil hayvan", "Kabul edilmez"), ("Sigara", "Tüm alanlarda içilmez"), ("Parti", "Parti ve etkinlik yapılamaz"), ("Sessizlik saatleri", "23:00 – 07:00")]
TERMS_TR = f"""<p class="upd">Son güncelleme: {UPDATED_TR}</p>
<p>Bu koşullar, web sitemiz, WhatsApp veya e-posta yoluyla doğrudan bizimle yapılan konaklamalar için geçerlidir. Booking.com üzerinden yapılan rezervasyonlar Booking.com'un koşullarına tabidir.</p>
<h2>Hakkımızda</h2>{WHO_TR}
<h2>Rezervasyon</h2>
<p>Bize tarihlerinizi, kişi sayısını ve tercih ettiğiniz odayı gönderin. Size müsaitlik ve fiyat bilgisiyle dönüş yaparız. Rezervasyonunuz, size e-posta veya WhatsApp ile yazılı olarak onayladığımızda kesinleşir.</p>
<h2>Fiyatlar ve ödeme</h2>
<ul><li>Fiyatlar euro cinsindendir. Size onayladığımız fiyata KDV dahildir; yasal olarak gereken diğer ücretler onayımızda belirtilir.</li>
<li>Ödeme yöntemini ve zamanını rezervasyonunuzu onaylarken sizinle birlikte belirleriz. Yunan yasaları nakit ödemeleri 500 € ile sınırlar; daha yüksek tutarlar kart veya banka havalesi ile ödenir.</li></ul>
<h2>İptaller</h2>
<ul><li>Doğrudan rezervasyonlar, aynı oda ve tarihler için Booking.com ilanımızdaki iptal politikasının aynısına tabidir. Kesin iptal koşullarını yazılı onayımızda belirtiriz.</li>
<li>Uzaktan satışlar için geçerli 14 günlük cayma hakkı, belirli tarihler için rezerve edilen konaklamalara uygulanmaz (2011/83/AB sayılı Direktif, madde 16(l)).</li></ul>
<h2>Ev kuralları</h2>{rl(RULES_TR)}
<p>Odalar en fazla 3 yetişkin veya 4 kişi (2 yetişkin ve 2 çocuk) içindir. Lütfen daireye özen gösterin; normal kullanımı aşan hasarlar ücretlendirilebilir.</p>
<h2>Sorular ve şikâyetler</h2>
<p>Bir sorun olursa lütfen <a href="mailto:{EMAIL}">{EMAIL}</a> adresinden bize bildirin, çözmek için elimizden geleni yaparız. Tüketiciler ayrıca Yunanistan Tüketici Ombudsmanı'na (<a href="https://www.synigoroskatanaloti.gr">www.synigoroskatanaloti.gr</a>) başvurabilir. Bu koşullar Yunan hukukuna tabidir.</p>"""

CSS = """:root{color-scheme:light dark;--bg:light-dark(#fbf9f5,#171513);--ink:light-dark(#24201c,#efe9e1);--muted:light-dark(#6f665c,#b3a99c);--line:light-dark(#e7e0d6,#35302b);--oak:light-dark(#b98a5c,#c99a6a);--oak-soft:light-dark(#efe3d4,#2c2620)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:300 16.5px/1.65 Commissioner,system-ui,sans-serif}
a{color:var(--oak)}header{border-bottom:1px solid var(--line);padding:14px max(5vw,18px);display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
header img{height:46px;width:auto}header nav{display:flex;gap:18px;font-size:15px}header nav a{color:var(--ink);text-decoration:none}
main{max-width:780px;margin:0 auto;padding:clamp(28px,5vw,64px) max(5vw,18px)}
h1{font-weight:200;font-size:clamp(36px,5vw,52px);line-height:1.1;margin:0 0 8px}h2{font-weight:400;font-size:22px;margin:34px 0 10px}
.upd{color:var(--muted);font-size:14px}ul{padding-left:20px}li{margin:4px 0}
.lang{display:flex;gap:10px;margin:14px 0 26px}.lang a{border:1px solid var(--line);padding:6px 14px;border-radius:99px;text-decoration:none;color:var(--ink);font-size:14px}
section+section{border-top:1px solid var(--line);margin-top:48px;padding-top:8px}
footer{border-top:1px solid var(--line);padding:24px max(5vw,18px);font-size:13px;color:var(--muted);text-align:center}"""

def page(slug, title_en, title_el, en, el, title_tr=None, tr=None):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title_en} | Aetherion Urban Elegance</title><meta name="description" content="{title_en} of Aetherion Urban Elegance, Nea Chili, Alexandroupoli.">
<link rel="canonical" href="https://aetherion-elegance.gr/{slug}/"><meta name="robots" content="index, follow">
<link rel="icon" type="image/png" href="/img/icon.png"><link rel="stylesheet" href="/fonts/fonts.css"><style>{CSS}</style></head>
<body><header><a href="/"><img src="/img/logo.png" alt="Aetherion Urban Elegance" width="180" height="108"></a>
<nav><a href="/">Home</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></nav></header>
<main><div class="lang"><a href="#en">English</a><a href="#el" lang="el">Ελληνικά</a>{'<a href="#tr" lang="tr">Türkçe</a>' if tr else ""}</div>
<section id="en"><h1>{title_en}</h1>{en}</section>
<section id="el" lang="el"><h1>{title_el}</h1>{el}</section>{f'<section id="tr" lang="tr"><h1>{title_tr}</h1>{tr}</section>' if tr else ""}</main>
<footer>© 2026 Aetherion Urban Elegance · {COMPANY} · ΓΕΜΗ {GEMI} · VAT {VAT}</footer></body></html>
"""

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for slug, ten, tel, en, el, ttr, tr in [("privacy", "Privacy notice", "Πολιτική απορρήτου", PRIVACY_EN, PRIVACY_EL, None, None), ("terms", "Booking terms", "Όροι κράτησης", TERMS_EN, TERMS_EL, "Rezervasyon koşulları", TERMS_TR)]:
    os.makedirs(os.path.join(root, slug), exist_ok=True)
    open(os.path.join(root, slug, "index.html"), "w", encoding="utf-8").write(page(slug, ten, tel, en, el, ttr, tr))
print("built privacy, terms")

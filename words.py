WORDS = [
    # ---------------- Heyvanlar
    "pişik", "it", "at", "inək", "qoyun", "keçi", "dovşan", "canavar", "tülkü", "ayı",
    "aslan", "pələng", "fil", "zürafə", "meymun", "timsah", "dəvə", "qartal", "bayquş", "balıq",
    "ilan", "qurbağa", "arı", "kəpənək", "qarışqa", "yarasa", "dəniz atı", "pinqvin", "delfin", "xoruz",
    "toyuq", "ördək", "qaz", "hinduşka", "göyərçin", "sərçə", "qarğa", "leylək", "tutuquşu", "bülbül",
    "əqrəb", "hörümçək", "milçək", "ağcaqanad", "qurd", "ceyran", "maral", "dovşan", "sincab", "kirpi",
    "siçan", "siçovul", "eşşək", "dana", "quzu", "buzov", "balina", "köpək balığı", "xərçəng", "ahtapot",
    "tısbağa", "kərtənkələ", "xameleon", "gorilla", "panda", "kenquru", "zebra", "begemot", "kərgədan",
    "leopard", "çaqqal", "porsuq", "samur", "qunduz", "su samuru", "flaminqo", "tovuz quşu", "durna", "qırğı",

    # ---------------- Yeməklər və içkilər
    "plov", "dolma", "kabab", "qutab", "dönər", "paxlava", "şəkərbura", "bozbaş", "düşbərə", "lavaş",
    "çay", "qəhvə", "alma", "armud", "nar", "üzüm", "qarpız", "limon", "pomidor", "xiyar",
    "kartof", "soğan", "sarımsaq", "bibər", "badımcan", "kələm", "yerkökü", "turp", "göbələk", "qarğıdalı",
    "banan", "portağal", "mandarin", "şaftalı", "ərik", "gilas", "albalı", "çiyələk", "innab", "heyva",
    "xurma", "əncir", "qoz", "fındıq", "badam", "kişmiş", "bal", "qaymaq", "pendir", "yoğurt",
    "ayran", "süd", "çörək", "tort", "peçenye", "şokolad", "dondurma", "konfet", "piti", "xəngəl",
    "kükü", "lüləkabab", "tikə kabab", "sac", "qovurma", "yarpaq dolması", "levengi", "firni", "şirin çay", "armudu stəkan",
    "sup", "salat", "omlet", "yumurta", "pizza", "burger", "sendviç", "makaron", "sosis", "kolbasa",
    "kompot", "limonad", "şirə", "su", "buz", "qəlyan", "samovar", "çaydan", "nəlbəki", "qaşıq",

    # ---------------- Məişət əşyaları
    "telefon", "kompüter", "televizor", "soyuducu", "saat", "açar", "qayçı", "güzgü", "çətir", "çanta",
    "kitab", "qələm", "dəftər", "lampa", "mebel", "divan", "stol", "stul", "yorğan", "balış",
    "gözlük", "şapka", "ayaqqabı", "corab", "köynək", "pal-paltar", "velosiped", "maşın", "təyyarə", "qatar",
    "ütü", "tozsoran", "paltaryuyan", "çaydan", "tava", "qazan", "bıçaq", "çəngəl", "boşqab", "stəkan",
    "pərdə", "xalça", "xalat", "şkaf", "çarpayı", "güzgü", "daraq", "diş fırçası", "sabun", "dəsmal",
    "çiçək qabı", "şam", "kibrit", "çıraq", "fənər", "çəkic", "mismar", "mişar", "balta",
    "kürək", "dirgək", "nərdivan", "vedrə", "süpürgə", "açarlıq", "pul kisəsi", "cib telefonu", "qulaqlıq",
    "printer", "klaviatura", "siçan", "monitor", "planşet", "noutbuk", "şarj cihazı", "pult", "radio", "mikrodalğalı soba",
    "kondisioner", "isidici", "fen", "tıraş maşını", "ətir", "kosmetika", "ruj", "saat qolu", "üzük", "boyunbağı",
    "toqqa", "kəmər", "qalstuk", "palto", "gödəkcə", "şalvar", "ətək", "paltar", "şərf", "əlcək",

    # ---------------- Peşələr
    "həkim", "müəllim", "polis", "aşpaz", "sürücü", "pilot", "bərbər", "ressam", "müğənni", "futbolçu",
    "yanğınsöndürən", "astronavt", "fotoqraf", "dərzi", "bağban", "inşaatçı", "jurnalist", "aktyor", "rəqqas", "kapitan",
    "mühəndis", "proqramçı", "hüquqşünas", "hakim", "vəkil", "diş həkimi", "tibb bacısı", "əczaçı", "satıcı", "kassir",
    "ofisiant", "dülgər", "usta", "çoban", "fermer", "balıqçı", "dənizçi", "əsgər", "general", "prezident",
    "alim", "professor", "tələbə", "şagird", "rejissor", "yazıçı", "şair", "bəstəkar", "dirijor", "sirk artisti",
    "təmizlikçi", "poçtalyon", "kuryer", "taksi sürücüsü", "mexanik", "elektrik", "santexnik", "memar", "dizayner", "qəssab",

    # ---------------- Yerlər, şəhərlər, təbiət
    "Bakı", "Gəncə", "Şuşa", "Qobustan", "Xəzər dənizi", "Qız qalası", "dağ", "meşə", "göl", "çay",
    "dəniz", "sahil", "şəlalə", "vulkan", "səhra", "ada", "körpü", "məktəb", "xəstəxana", "bazar",
    "Şəki", "Lənkəran", "Quba", "Qəbələ", "Naxçıvan", "Sumqayıt", "Mingəçevir", "Şirvan", "Xınalıq", "Laçın",
    "Kəlbəcər", "Füzuli", "Ağdam", "Xankəndi", "Cıdır düzü", "Bibiheybət", "Atəşgah", "Yanardağ", "Qalaaltı", "Dənizkənarı bulvar",
    "Alov qüllələri", "Heydər Əliyev Mərkəzi", "metro", "aeroport", "vağzal", "park", "meydan", "küçə", "prospekt", "tunel",
    "mağara", "təpə", "dərə", "vadi", "bulaq", "çəmən", "tarla", "bağ", "oazis", "buzlaq",
    "okean", "qum", "daş", "qaya", "torpaq", "kül", "alov", "tüstü", "duman", "şaxta",
    "cəngəllik", "ada", "yarımada", "körfəz", "liman", "mayak", "gəmi", "qayıq", "sal", "sualtı qayıq",

    # ---------------- Hava və kosmos
    "qar", "yağış", "ildırım", "göy qurşağı", "ulduz", "ay", "günəş", "kosmos", "külək", "tufan",
    "dolu", "çovğun", "şeh", "bulud", "tornado", "zəlzələ", "sel", "quraqlıq", "istilik", "soyuq",
    "planet", "Mars", "Yupiter", "Saturn", "Yer kürəsi", "peyk", "raket", "kosmik stansiya", "meteor", "komet",
    "qara dəlik", "qalaktika", "gecə", "səhər", "axşam", "günorta", "fəsil", "yaz", "yay", "payız",

    # ---------------- Hərəkətlər və fəaliyyətlər
    "yuxu", "gülüş", "rəqs", "üzgüçülük", "futbol", "şahmat", "nərd", "toy", "ad günü", "bayram",
    "Novruz", "xonça", "səməni", "kosa-kosa", "çillə", "ziyafət", "qonaqlıq", "səyahət", "ova getmək", "balıq tutmaq",
    "qaçış", "tullanma", "sürüşmə", "xizək", "konkisürmə", "boks", "güləş", "cüdo", "voleybol", "basketbol",
    "tennis", "üzmə", "atçılıq", "alpinizm", "velosiped sürmək", "yoga", "idman", "qaçmaq", "əsnəmək", "asqırmaq",
    "ağlamaq", "gülmək", "qışqırmaq", "pıçıldamaq", "öpmək", "qucaqlamaq", "təəccüblənmək", "qorxmaq", "utanmaq", "darıxmaq",
    "yemək bişirmək", "təmizlik", "alış-veriş", "yatmaq", "oyanmaq", "paltar yumaq", "diş təmizləmək", "tər tökmək", "dişləmək", "tüpürmək",
    "oxumaq", "yazmaq", "çəkmək", "oynamaq", "mahnı oxumaq", "fotoşəkil çəkmək", "video çəkmək", "mesaj yazmaq", "zəng etmək", "sürücülük",

    # ---------------- Musiqi və mədəniyyət
    "gitara", "tar", "kaman", "nağara", "mikrofon", "piano", "skripka", "saz", "balaban", "qaval",
    "muğam", "aşıq", "xalça toxumaq", "xalçaçılıq", "miniatür", "teatr", "kino", "sirk", "muzey", "kitabxana",
    "konsert", "festival", "opera", "balet", "heykəl", "rəsm", "şəkil", "kukla", "maska", "karnaval",
    "Nizami", "Füzuli", "Koroğlu", "Dədə Qorqud", "Leyli və Məcnun", "Üzeyir Hacıbəyli", "Arşın mal alan", "Qarabağ şikəstəsi", "Çay", "Səməni",

    # ---------------- Texnologiya
    "robot", "internet", "kamera", "dron", "oyun konsolu", "virtual reallıq", "süni intellekt", "sosial şəbəkə", "Instagram", "Telegram",
    "WhatsApp", "YouTube", "Google", "elektron poçt", "parol", "şifrə", "proqram", "tətbiq", "sayt", "axtarış",
    "batareya", "adapter", "kabel", "simsiz", "Wi-Fi", "server", "virus", "ekran", "foto", "video",

    # ---------------- Nəqliyyat
    "avtobus", "taksi", "metro qatarı", "tramvay", "trolleybus", "motosiklet", "skuter", "traktor", "yük maşını", "təcili yardım",
    "yanğınsöndürən maşın", "polis maşını", "helikopter", "paraşüt", "hava şarı", "lift", "eskalator", "svetofor", "yol nişanı",

    # ---------------- Bədən üzvləri və insan
    "baş", "göz", "qulaq", "burun", "ağız", "diş", "dil", "saç", "bığ", "saqqal",
    "əl", "barmaq", "dırnaq", "ayaq", "diz", "çiyin", "boyun", "qarın", "ürək", "beyin",
    "ana", "ata", "nənə", "baba", "qardaş", "bacı", "dayı", "xala", "əmi", "bibi",
    "uşaq", "körpə", "gənc", "qoca", "oğlan", "qız", "qonşu", "dost", "düşmən", "padşah",

    # ---------------- Fantaziya və əyləncə
    "div", "pəri", "əjdaha", "cin", "quldur", "korsan", "ninja", "cadugər", "sehrbaz", "şahzadə",
    "kral", "kraliça", "qılınc", "qalxan", "xəzinə", "xəritə", "qala", "zindan", "şüşə dağ", "uçan xalça",
    "dinozavr", "ufo", "zombi", "vampir", "xəyal", "kabus", "yuxu görmək", "sehrli çıraq", "tilsim", "bayraq",

    # ---------------- Məktəb və ofis
    "dərs", "imtahan", "qiymət", "tənəffüs", "lövhə", "təbaşir", "karandaş", "pozan", "xətkeş", "kalkulyator",
    "portfel", "sinif", "direktor", "yoxlama", "ev tapşırığı", "diplom", "sertifikat", "iclas", "müsahibə", "maaş",
    "zərf", "məktub", "marka", "qovluq", "stapler", "imza", "möhür", "sənəd",
]

# Təkrarları sil (sıra qorunur)
WORDS = list(dict.fromkeys(WORDS))

from flask import Flask, render_template_string, request

app = Flask(__name__)

# Örnek Hile Veritabanı (İleride bunu JSON veya SQLite'a taşırız)
HILELER = {
    "gta-5": {
        "ad": "GTA 5",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük (5 Dakika)", "kod": "PAINKILLER"},
                {"kategori": "Karakter", "isim": "Can ve Zırh Doldur", "kod": "TURTLE"},
                {"kategori": "Silah", "isim": "Tüm Silahlar ve Cephane", "kod": "TOOLUP"},
                {"kategori": "Araç", "isim": "Comet Spor Araba", "kod": "COMET"},
                {"kategori": "Araç", "isim": "Buzzard Helikopter", "kod": "BUZZOFF"},
            ],
            "PlayStation": [
                {"kategori": "Karakter", "isim": "Can ve Zırh Doldur", "kod": "Daire, L1, Üçgen, R2, X, Kare, Daire, Sağ, Kare, L1, L1, L1"},
            ]
        }
    },
    "rdr-2": {
        "ad": "Red Dead Redemption 2",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Sınırsız Cephane", "kod": "Abundance is the dullest desire"},
                {"kategori": "Genel", "isim": "500 Dolar Ekle", "kod": "Greed is now a virtue"},
                {"kategori": "Karakter", "isim": "Can, Dayanıklılık ve Dead Eye Doldur", "kod": "You flourish before you die"},
                {"kategori": "At", "isim": "Yarış Atı Çağır", "kod": "Run! Run! Run!"},
            ]
        }
    }
}

HTML_SABLON = """
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Güvenilir Oyun Hile Kodları</title>
    <style>
                body {
            font-family: system-ui, -apple-system, 'Segoe UI', Roboto, Arial, sans-serif;
            color: #ecfdf5;
            max-width: 820px;
            margin: 0 auto;
            padding: 28px 20px;
            min-height: 100vh;
            background-color: #040806;
            background-image:
                radial-gradient(circle at 12% 14%, rgba(34, 197, 94, 0.28), transparent 42%),
                radial-gradient(circle at 88% 18%, rgba(16, 185, 129, 0.22), transparent 45%),
                radial-gradient(circle at 50% 92%, rgba(5, 150, 105, 0.26), transparent 52%),
                linear-gradient(180deg, rgba(6, 12, 9, 0.55) 0%, rgba(3, 6, 5, 0.94) 100%);
            background-attachment: fixed;
            position: relative;
            overflow-x: hidden;
        }
        body::before {
            content: "";
            position: fixed;
            inset: 0;
            pointer-events: none;
            z-index: -1;
            background-image:
                linear-gradient(rgba(74, 222, 128, 0.045) 1px, transparent 1px),
                linear-gradient(90deg, rgba(74, 222, 128, 0.045) 1px, transparent 1px);
            background-size: 48px 48px;
            mask-image: radial-gradient(circle at 50% 35%, black 25%, transparent 85%);
        }
        h1, h2 { color: #00e676; }
        .oyun-kart {
            background: rgba(12, 22, 17, 0.72);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(74, 222, 128, 0.18);
            padding: 15px 18px;
            margin-bottom: 14px;
            border-radius: 12px;
            transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease, background 0.18s ease;
        }
        .oyun-kart:hover {
            transform: translateY(-2px);
            background: rgba(18, 36, 27, 0.88);
            border-color: rgba(74, 222, 128, 0.55);
            box-shadow: 0 12px 28px rgba(0, 0, 0, 0.5), 0 0 22px rgba(34, 197, 94, 0.18);
        }
        .oyun-kart a { color: #fff; text-decoration: none; font-size: 20px; font-weight: bold; }
        .kod-satir {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: rgba(20, 32, 26, 0.75);
            border: 1px solid rgba(74, 222, 128, 0.12);
            padding: 10px 14px;
            margin-bottom: 8px;
            border-radius: 8px;
        }
        .kod { font-family: monospace; color: #ffca28; font-size: 15px; }
        button { background: #00e676; border: none; padding: 6px 12px; border-radius: 4px; cursor: pointer; font-weight: bold; }
        button:hover { background: #00c853; }
 
    </style>
</head>
<body>
    <h1><a href="/" style="color:#00e676; text-decoration:none;">🎮 HileKodu Merkezi</a></h1>
    {% if not oyun %}
        <p>Doğrulanmış, reklamsız ve tek tıkla kopyalanabilir oyun hileleri.</p>
        {% for slug, veri in hileler.items() %}
            <div class="oyun-kart">
                <a href="/oyun/{{ slug }}">{{ veri.ad }} Hile Kodları →</a>
            </div>
        {% endfor %}
    {% else %}
        <h2>{{ oyun.ad }} Hile Kodları</h2>
        {% for platform, liste in oyun.platformlar.items() %}
            <h3>{{ platform }}</h3>
            {% for h in liste %}
                <div class="kod-satir">
                    <div>
                        <strong>{{ h.isim }}</strong> <small>({{ h.kategori }})</small><br>
                        <span class="kod" id="kod-{{ loop.index }}">{{ h.kod }}</span>
                    </div>
                    <button onclick="kopyala('{{ h.kod }}', this)">Kopyala</button>
                </div>
            {% endfor %}
        {% endfor %}
        <p><a href="/" style="color:#00e676;">← Tüm Oyunlara Dön</a></p>
    {% endif %}

    <script>
        function kopyala(metin, btn) {
            navigator.clipboard.writeText(metin);
            let eski = btn.innerText;
            btn.innerText = "Kopyalandı!";
            setTimeout(() => btn.innerText = eski, 1500);
        }
    </script>
</body>
</html>
"""


EK_HILELER = {
    "gta-san-andreas": {
        "ad": "GTA San Andreas",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Can, Zırh ve 250.000 Dolar", "kod": "HESOYAM"},
                {"kategori": "Karakter", "isim": "Sınırsız Can", "kod": "BAGUVIX"},
                {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "LXGIWYL"},
                {"kategori": "Araç", "isim": "Jetpack", "kod": "ROCKETMAN"},
                {"kategori": "Aranma", "isim": "Aranma Seviyesini Sıfırla", "kod": "TURNDOWNTHEHEAT"},
            ]
        },
    },
    "gta-vice-city": {
        "ad": "GTA Vice City",
        "platformlar": {
            "PC": [
                {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "THUGSTOOLS"},
                {"kategori": "Karakter", "isim": "Tam Can", "kod": "ASPIRINE"},
                {"kategori": "Karakter", "isim": "Tam Zırh", "kod": "PRECIOUSPROTECTION"},
                {"kategori": "Aranma", "isim": "Aranma Seviyesini Artır", "kod": "YOUWONTTAKEMEALIVE"},
                {"kategori": "Araç", "isim": "Tank (Rhino)", "kod": "PANZER"},
            ]
        },
    },
    "gta-iv": {
        "ad": "GTA IV",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Can ve Zırh Doldur", "kod": "482-555-0100"},
                {"kategori": "Silah", "isim": "Silah Paketi", "kod": "486-555-0150"},
                {"kategori": "Aranma", "isim": "Aranma Seviyesini Sil", "kod": "267-555-0100"},
                {"kategori": "Araç", "isim": "SuperGT", "kod": "227-555-0168"},
            ]
        },
    },
    "the-sims-4": {
        "ad": "The Sims 4",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Hileleri Aktifleştir", "kod": "testingcheats true"},
                {"kategori": "Para", "isim": "50.000 Simoleon Ekle", "kod": "motherlode"},
                {"kategori": "Para", "isim": "1.000 Simoleon Ekle", "kod": "kaching"},
                {"kategori": "İhtiyaç", "isim": "İhtiyaçları Doldur (Shift+Click)", "kod": "Make Happy"},
            ]
        },
    },
    "age-of-empires-1": {
        "ad": "Age of Empires I",
        "platformlar": {
            "PC": [
                {"kategori": "Kaynak", "isim": "1000 Yiyecek, Odun, Altın ve Taş", "kod": "PEPPERONI PIZZA"},
                {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "COINAGE"},
                {"kategori": "Birim", "isim": "Lazerli Araba", "kod": "PHOTON MAN"},
                {"kategori": "Oyun", "isim": "Haritayı Aç", "kod": "REVEAL MAP"},
            ]
        },
    },
    "gta-3": {
        "ad": "GTA III",
        "platformlar": {
            "PC": [
                {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "GUNSGUNSGUNS"},
                {"kategori": "Karakter", "isim": "Tam Can", "kod": "GESUNDHEIT"},
                {"kategori": "Para", "isim": "250.000 Dolar", "kod": "IFIWEREARICHMAN"},
                {"kategori": "Aranma", "isim": "Aranma Sıfırla", "kod": "NOPOLICEPLEASE"},
            ]
        },
    },
    "rdr-1": {
        "ad": "Red Dead Redemption 1",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "THE ROOT OF ALL EVIL, WE THANK YOU!"},
                {"kategori": "Silah", "isim": "Silah Seti", "kod": "HUMANKIND WINS NATIVE FORTUNE"},
                {"kategori": "At", "isim": "Sınırsız At Dayanıklılığı", "kod": "MAKE LIKE A TREE AND LEAVE"},
            ]
        },
    },
    "bully": {
        "ad": "Bully",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Tüm Silahlar", "kod": "Weapon Unlock (Mod/Konsol)"},
                {"kategori": "Karakter", "isim": "Sınırsız Dayanıklılık", "kod": "Stamina Boost"},
            ]
        },
    },
    "age-of-empires-2": {
        "ad": "Age of Empires II",
        "platformlar": {
            "PC": [
                {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "ROBINHOOD"},
                {"kategori": "Kaynak", "isim": "1000 Yiyecek", "kod": "CHEESE STEAK JIMMY'S"},
                {"kategori": "Birim", "isim": "Kobra Araba", "kod": "HOW DO YOU TURN THIS ON"},
                {"kategori": "Oyun", "isim": "Sisi Kaldır", "kod": "MARCO"},
            ]
        },
    },
    "age-of-mythology": {
        "ad": "Age of Mythology",
        "platformlar": {
            "PC": [
                {"kategori": "Kaynak", "isim": "1000 Tüm Kaynaklar", "kod": "JUNK FOOD NIGHT"},
                {"kategori": "Birim", "isim": "Lazer Ayı", "kod": "O CANADA"},
                {"kategori": "Oyun", "isim": "Haritayı Göster", "kod": "LAY OF THE LAND"},
            ]
        },
    },
    "minecraft": {
        "ad": "Minecraft",
        "platformlar": {
            "PC": [
                {"kategori": "Mod", "isim": "Yaratıcı Mod", "kod": "/gamemode creative"},
                {"kategori": "Mod", "isim": "Hayatta Kalma Modu", "kod": "/gamemode survival"},
                {"kategori": "Zaman", "isim": "Gündüz Yap", "kod": "/time set day"},
                {"kategori": "Hava", "isim": "Havayı Aç", "kod": "/weather clear"},
            ]
        },
    },
    "skyrim": {
        "ad": "The Elder Scrolls V: Skyrim",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "tgm"},
                {"kategori": "Envanter", "isim": "Sınırsız Taşıma", "kod": "player.modav carryweight 10000"},
                {"kategori": "Para", "isim": "Altın Ekle", "kod": "player.additem f 10000"},
            ]
        },
    },
    "fallout-4": {
        "ad": "Fallout 4",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "tgm"},
                {"kategori": "Envanter", "isim": "Caps Ekle", "kod": "player.additem 0000000f 5000"},
                {"kategori": "Genel", "isim": "Noclip", "kod": "tcl"},
            ]
        },
    },
    "fallout-new-vegas": {
        "ad": "Fallout: New Vegas",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "tgm"},
                {"kategori": "Para", "isim": "Caps Ekle", "kod": "player.additem 000000f 10000"},
            ]
        },
    },
    "witcher-3": {
        "ad": "The Witcher 3: Wild Hunt",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "god"},
                {"kategori": "Para", "isim": "Kron Ekle", "kod": "addmoney(10000)"},
                {"kategori": "Seviye", "isim": "Seviye Atla", "kod": "levelup"},
            ]
        },
    },
    "the-sims-3": {
        "ad": "The Sims 3",
        "platformlar": {
            "PC": [
                {"kategori": "Para", "isim": "50.000 Simoleon", "kod": "motherlode"},
                {"kategori": "Genel", "isim": "Hileleri Aç", "kod": "testingcheatsenabled true"},
            ]
        },
    },
    "warcraft-3": {
        "ad": "Warcraft III",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "whosyourdaddy"},
                {"kategori": "Kaynak", "isim": "Altın ve Kereste", "kod": "greedisgood 10000"},
                {"kategori": "Oyun", "isim": "Hızlı İnşaat", "kod": "warpten"},
            ]
        },
    },
    "starcraft": {
        "ad": "StarCraft",
        "platformlar": {
            "PC": [
                {"kategori": "Kaynak", "isim": "Mineraller ve Gaz", "kod": "show me the money"},
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "power overwhelming"},
                {"kategori": "Oyun", "isim": "Harita Tam Açık", "kod": "black sheep wall"},
            ]
        },
    },
    "starcraft-2": {
        "ad": "StarCraft II",
        "platformlar": {
            "PC": [
                {"kategori": "Kaynak", "isim": "Kaynak Ekle", "kod": "TerribleTerribleDamage (Özel Harita)"},
                {"kategori": "Oyun", "isim": "Sisi Kaldır", "kod": "IseeDeadPeople (Özel Harita)"},
            ]
        },
    },
    "age-of-empires-3": {
        "ad": "Age of Empires III",
        "platformlar": {
            "PC": [
                {"kategori": "Kaynak", "isim": "10.000 Altın", "kod": "Medium Rare Please"},
                {"kategori": "Birim", "isim": "Canavar Kamyon", "kod": "Tuck Tuck Tuck"},
            ]
        },
    },
    "empire-earth": {
        "ad": "Empire Earth",
        "platformlar": {
            "PC": [
                {"kategori": "Kaynak", "isim": "Kaynak Doldur", "kod": "all your base are belong to us"},
                {"kategori": "Oyun", "isim": "Anında İnşaat", "kod": "boston milk"},
            ]
        },
    },
    "civilization-6": {
        "ad": "Civilization VI",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Debug Menüsü", "kod": "Config.ini -> EnableDebugMenu 1"},
                {"kategori": "Harita", "isim": "Haritayı Aç", "kod": "Reveal All (Debug)"},
            ]
        },
    },
    "cities-skylines": {
        "ad": "Cities: Skylines",
        "platformlar": {
            "PC": [
                {"kategori": "Ekonomi", "isim": "Sınırsız Para", "kod": "Unlimited Money (Mod)"},
                {"kategori": "Kilit", "isim": "Tüm Binalar Açık", "kod": "Unlock All (Mod)"},
            ]
        },
    },
    "sims-2": {
        "ad": "The Sims 2",
        "platformlar": {
            "PC": [
                {"kategori": "Para", "isim": "50.000 Simoleon", "kod": "motherlode"},
                {"kategori": "Para", "isim": "1.000 Simoleon", "kod": "kaching"},
            ]
        },
    },
    "mafia-1": {
        "ad": "Mafia (2002)",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Tam Can", "kod": "jizys"},
                {"kategori": "Silah", "isim": "Silah Paketi", "kod": "boxoftricks"},
            ]
        },
    },
    "mafia-2": {
        "ad": "Mafia II",
        "platformlar": {
            "PC": [
                {"kategori": "Silah", "isim": "Silah Kodu", "kod": "DLC / Trainer Gerekir"},
                {"kategori": "Araç", "isim": "Garaj Kodu", "kod": "DLC / Trainer Gerekir"},
            ]
        },
    },
    "sleeping-dogs": {
        "ad": "Sleeping Dogs",
        "platformlar": {
            "PC": [
                {"kategori": "Ekonomi", "isim": "Para/XP", "kod": "Oyun İçi Kıyafet Bonusları"},
            ]
        },
    },
    "saints-row-4": {
        "ad": "Saints Row IV",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Hile Menüsü", "kod": "Extras -> Cheats"},
                {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "unlockall"},
            ]
        },
    },
    "just-cause-3": {
        "ad": "Just Cause 3",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Hileler", "kod": "DLC Air/Land/Sea Paketleri"},
            ]
        },
    },
    "watch-dogs-2": {
        "ad": "Watch Dogs 2",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Araştırma Puanı", "kod": "Harita Çantaları"},
            ]
        },
    },
    "cyberpunk-2077": {
        "ad": "Cyberpunk 2077",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Para Ekle", "kod": "Game.AddToInventory(\"Items.money\", 50000)"},
                {"kategori": "Konsol", "isim": "Cephaneyi Doldur", "kod": "Game.AddToInventory(\"Ammo.Heavy\", 500)"},
            ]
        },
    },
    "oblivion": {
        "ad": "The Elder Scrolls IV: Oblivion",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "tgm"},
                {"kategori": "Para", "isim": "Altın Ekle", "kod": "player.additem f 1000"},
            ]
        },
    },
    "morrowind": {
        "ad": "The Elder Scrolls III: Morrowind",
        "platformlar": {
            "PC": [
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "tgm"},
                {"kategori": "Oyun", "isim": "Harita Aç", "kod": "fillmap"},
            ]
        },
    },
    "dragon-age-inquisition": {
        "ad": "Dragon Age: Inquisition",
        "platformlar": {
            "PC": [
                {"kategori": "Kaynak", "isim": "Malzeme Çoğaltma", "kod": "Depo/Sandık Yöntemi"},
            ]
        },
    },
    "mass-effect-2": {
        "ad": "Mass Effect 2",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Kredi Ekle", "kod": "givemoney 50000"},
            ]
        },
    },
    "doom-eternal": {
        "ad": "DOOM Eternal",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Hile Kodları", "kod": "Görevdeki Disketler (Cheat Codes)"},
            ]
        },
    },
    "half-life-2": {
        "ad": "Half-Life 2",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "sv_cheats 1"},
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "god"},
                {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "impulse 101"},
            ]
        },
    },
    "half-life-1": {
        "ad": "Half-Life",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "sv_cheats 1"},
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "/god"},
            ]
        },
    },
    "portal-2": {
        "ad": "Portal 2",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "sv_cheats 1"},
                {"kategori": "Hareket", "isim": "Noclip", "kod": "noclip"},
            ]
        },
    },
    "counter-strike-16": {
        "ad": "Counter-Strike 1.6",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "sv_cheats 1"},
                {"kategori": "Bölüm", "isim": "Harita Değiştir", "kod": "changelevel de_dust2"},
            ]
        },
    },
    "terraria": {
        "ad": "Terraria",
        "platformlar": {
            "PC": [
                {"kategori": "Mod", "isim": "Yaratıcı Mod", "kod": "Journey Mode"},
            ]
        },
    },
    "stardew-valley": {
        "ad": "Stardew Valley",
        "platformlar": {
            "PC": [
                {"kategori": "İsim", "isim": "Eşya Kodu Hilesi", "kod": "[ID] (Hayvan/Karakter İsim Hilesi)"},
            ]
        },
    },
    "factorio": {
        "ad": "Factorio",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Eşya Ver", "kod": "/c game.player.insert{name='iron-plate', count=100}"},
            ]
        },
    },
    "rimworld": {
        "ad": "RimWorld",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Geliştirici Modu", "kod": "Options -> Development mode"},
            ]
        },
    },
    "total-war-rome-2": {
        "ad": "Total War: Rome II",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Mod Desteği", "kod": "Steam Workshop"},
            ]
        },
    },
    "mount-and-blade-warband": {
        "ad": "Mount & Blade: Warband",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Hileleri Aç", "kod": "Launcher -> Configure -> Enable Cheats"},
                {"kategori": "Hareket", "isim": "Haritada Işınlanma", "kod": "Ctrl + Sol Tık"},
            ]
        },
    },
    "mount-and-blade-2": {
        "ad": "Mount & Blade II: Bannerlord",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "config.cheat_mode 1"},
            ]
        },
    },
    "need-for-speed-most-wanted": {
        "ad": "NFS Most Wanted (2005)",
        "platformlar": {
            "PC": [
                {"kategori": "Araç", "isim": "Castrol Ford GT", "kod": "castrol"},
                {"kategori": "Araç", "isim": "Burger King Challenge", "kod": "burgerking"},
            ]
        },
    },
}

HILELER.update(EK_HILELER)
EK_HILELER_2 = {
    "need-for-speed-underground-2": {
        "ad": "NFS Underground 2",
        "platformlar": {
            "PC": [
                {"kategori": "Araç", "isim": "Ekstra Araçlar (Ana Menü)", "kod": "ordermycareer"},
                {"kategori": "Modifiye", "isim": "Performans Parçaları", "kod": "regmyride"},
            ]
        },
    },
    "need-for-speed-carbon": {
        "ad": "NFS Carbon",
        "platformlar": {
            "PC": [
                {"kategori": "Para", "isim": "Ekstra Nakit (Bonus)", "kod": "canyonalltheway"},
                {"kategori": "Ekip", "isim": "Sınırsız Mürettebat", "kod": "friendlyneighbors"},
            ]
        },
    },
    "far-cry-3": {
        "ad": "Far Cry 3",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Hızlı Seyahat / Kuleler", "kod": "Oyun İçi Kule Aktivasyonu"},
            ]
        },
    },
    "far-cry-5": {
        "ad": "Far Cry 5",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Arcade Modu", "kod": "Ana Menü -> Arcade"},
            ]
        },
    },
    "assassins-creed-2": {
        "ad": "Assassin's Creed II",
        "platformlar": {
            "PC": [
                {"kategori": "Zırh", "isim": "Altair Zırhı", "kod": "6 Suikastçi Mührü"},
            ]
        },
    },
    "assassins-creed-brotherhood": {
        "ad": "Assassin's Creed: Brotherhood",
        "platformlar": {
            "PC": [
                {"kategori": "Görev", "isim": "Sanal Eğitim Hileleri", "kod": "DNA -> Virtual Training"},
            ]
        },
    },
    "batman-arkham-city": {
        "ad": "Batman: Arkham City",
        "platformlar": {
            "PC": [
                {"kategori": "Kostüm", "isim": "Kostüm Kilidi", "kod": "Ana Menü Tuş Kombinasyonu"},
            ]
        },
    },
    "borderlands-2": {
        "ad": "Borderlands 2",
        "platformlar": {
            "PC": [
                {"kategori": "Ganimet", "isim": "Shift Kodları", "kod": "Extras -> Shift Code"},
            ]
        },
    },
    "bioshock-infinite": {
        "ad": "BioShock Infinite",
        "platformlar": {
            "PC": [
                {"kategori": "Mod", "isim": "1999 Modu", "kod": "UpDownUpDownLeftRightLeftRightBA"},
            ]
        },
    },
    "dishonored": {
        "ad": "Dishonored",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Debug / Mod", "kod": "INI Dosyası Düzenleme"},
            ]
        },
    },
    "deus-ex-human-revolution": {
        "ad": "Deus Ex: Human Revolution",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Geliştirici Modu", "kod": "Debug Build / Trainer"},
            ]
        },
    },
    "max-payne-2": {
        "ad": "Max Payne 2",
        "platformlar": {
            "PC": [
                {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "coder"},
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "god"},
            ]
        },
    },
    "max-payne-3": {
        "ad": "Max Payne 3",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Grindhouse / Score Attack", "kod": "Oyun İçi Modlar"},
            ]
        },
    },
    "hitman-blood-money": {
        "ad": "Hitman: Blood Money",
        "platformlar": {
            "PC": [
                {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "Invisible / Config Ayarı"},
            ]
        },
    },
    "left-4-dead-2": {
        "ad": "Left 4 Dead 2",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "sv_cheats 1"},
                {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "god"},
            ]
        },
    },
    "team-fortress-2": {
        "ad": "Team Fortress 2",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Yerel Sunucu Hilesi", "kod": "sv_cheats 1"},
            ]
        },
    },
    "garrys-mod": {
        "ad": "Garry's Mod",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Ölümsüzlük", "kod": "god"},
                {"kategori": "Hareket", "isim": "Uçma", "kod": "noclip"},
            ]
        },
    },
    "subnautica": {
        "ad": "Subnautica",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Oksijen Sınırsız", "kod": "oxygen"},
                {"kategori": "Araç", "isim": "Mavi Planlar", "kod": "unlockall"},
            ]
        },
    },
    "the-forest": {
        "ad": "The Forest",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Geliştirici Konsolu", "kod": "developermodeon"},
                {"kategori": "İnşaat", "isim": "Hızlı İnşaat", "kod": "buildhack"},
            ]
        },
    },
    "valheim": {
        "ad": "Valheim",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Geliştirici Modu", "kod": "devcommands"},
                {"kategori": "Hareket", "isim": "Uçma", "kod": "fly"},
            ]
        },
    },
    "terraria-tmod": {
        "ad": "Don't Starve Together",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Tanrı Modu", "kod": "c_godmode()"},
            ]
        },
    },
    "dont-starve": {
        "ad": "Don't Starve",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Tanrı Modu", "kod": "GetPlayer().components.health:SetInvincible(true)"},
            ]
        },
    },
    "project-zomboid": {
        "ad": "Project Zomboid",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Debug Modu", "kod": "-debug (Başlatma Seçeneği)"},
            ]
        },
    },
    "state-of-decay-2": {
        "ad": "State of Decay 2",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Topluluk Editörü", "kod": "Mod / Save Editör"},
            ]
        },
    },
    "dying-light": {
        "ad": "Dying Light",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Geliştirici Planları", "kod": "Görev / Etkinlik"},
            ]
        },
    },
    "control": {
        "ad": "Control",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Erişilebilirlik Hileleri", "kod": "Options -> Gameplay -> Assists"},
            ]
        },
    },
    "alan-wake-2": {
        "ad": "Alan Wake 2",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Oyun İçi Yardımcılar", "kod": "Options -> Gameplay"},
            ]
        },
    },
    "resident-evil-4-remake": {
        "ad": "Resident Evil 4 Remake",
        "platformlar": {
            "PC": [
                {"kategori": "Bonus", "isim": "Bonus Silahlar", "kod": "CP Mağazası"},
            ]
        },
    },
    "metal-gear-solid-v": {
        "ad": "Metal Gear Solid V: TPP",
        "platformlar": {
            "PC": [
                {"kategori": "Kostüm", "isim": "Gizli Kıyafetler", "kod": "Geliştirme Ağacı"},
            ]
        },
    },
    "xcom-2": {
        "ad": "XCOM 2",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Tüm Teknolojiler", "kod": "GiveAllTech"},
            ]
        },
    },
    "crusader-kings-3": {
        "ad": "Crusader Kings III",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Hata Ayıklama", "kod": "-debug_mode"},
            ]
        },
    },
    "europa-universalis-4": {
        "ad": "Europa Universalis IV",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Para Ekle", "kod": "cash 5000"},
                {"kategori": "Konsol", "isim": "İnsan Gücü", "kod": "manpower 50"},
            ]
        },
    },
    "hearts-of-iron-4": {
        "ad": "Hearts of Iron IV",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Ekipman Ekle", "kod": "add_equipment 1000"},
                {"kategori": "Konsol", "isim": "Siyasi Güç", "kod": "pp 500"},
            ]
        },
    },
    "stellaris": {
        "ad": "Stellaris",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Mineraller", "kod": "minerals 10000"},
                {"kategori": "Konsol", "isim": "Enerji", "kod": "energy 10000"},
            ]
        },
    },
    "football-manager-24": {
        "ad": "Football Manager",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Oyun İçi Editör", "kod": "In-Game Editor (DLC)"},
            ]
        },
    },
    "fifa-career": {
        "ad": "EA FC / FIFA Kariyer",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Kadro / Bütçe", "kod": "Live Editor / Mod"},
            ]
        },
    },
    "pes-6": {
        "ad": "PES 6",
        "platformlar": {
            "PC": [
                {"kategori": "Mağaza", "isim": "PES Puanları", "kod": "Kupa / Lig Kilidi"},
            ]
        },
    },
    "rocket-league": {
        "ad": "Rocket League",
        "platformlar": {
            "PC": [
                {"kategori": "Antrenman", "isim": "Serbest Mod", "kod": "Free Play"},
            ]
        },
    },
    "trackmania": {
        "ad": "Trackmania",
        "platformlar": {
            "PC": [
                {"kategori": "Pist", "isim": "Editör", "kod": "Create -> Track Editor"},
            ]
        },
    },
    "euro-truck-simulator-2": {
        "ad": "Euro Truck Simulator 2",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Serbest Kamera", "kod": "uset g_developer \"1\""},
                {"kategori": "Hareket", "isim": "Yere İndir", "kod": "F9"},
            ]
        },
    },
    "american-truck-simulator": {
        "ad": "American Truck Simulator",
        "platformlar": {
            "PC": [
                {"kategori": "Konsol", "isim": "Geliştirici Modu", "kod": "uset g_developer \"1\""},
            ]
        },
    },
    "farming-simulator-22": {
        "ad": "Farming Simulator",
        "platformlar": {
            "PC": [
                {"kategori": "Ekonomi", "isim": "Para Modu", "kod": "Government Subsidy (Mod)"},
            ]
        },
    },
    "sims-1": {
        "ad": "The Sims 1",
        "platformlar": {
            "PC": [
                {"kategori": "Para", "isim": "1.000 Simoleon", "kod": "rosebud"},
                {"kategori": "Para", "isim": "Tekrarlayan Para", "kod": "!;!;!;!;"},
            ]
        },
    },
    "rollercoaster-tycoon-2": {
        "ad": "RollerCoaster Tycoon 2",
        "platformlar": {
            "PC": [
                {"kategori": "İsim", "isim": "Misafir Hilesi", "kod": "David Walsh"},
            ]
        },
    },
    "zoo-tycoon-2": {
        "ad": "Zoo Tycoon 2",
        "platformlar": {
            "PC": [
                {"kategori": "Para", "isim": "Para Ekle", "kod": "Shift+4"},
            ]
        },
    },
    "stronghold-crusader": {
        "ad": "Stronghold Crusader",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Ekonomi / Mod", "kod": "Unofficial Patch / Trainer"},
            ]
        },
    },
    "command-and-conquer-generals": {
        "ad": "C&C Generals",
        "platformlar": {
            "PC": [
                {"kategori": "Genel", "isim": "Skirmish Ayarları", "kod": "Başlangıç Kredisi"},
            ]
        },
    },
    "heroes-of-might-and-magic-3": {
        "ad": "Heroes of Might & Magic III",
        "platformlar": {
            "PC": [
                {"kategori": "Birim", "isim": "Kara Şövalyeler", "kod": "nwctheplank"},
                {"kategori": "Kaynak", "isim": "Kaynak Doldur", "kod": "nwcagents"},
            ]
        },
    },
    "diablo-2": {
        "ad": "Diablo II",
        "platformlar": {
            "PC": [
                {"kategori": "Tek Oyuncu", "isim": "Oyuncu Sayısı", "kod": "/players8"},
            ]
        },
    },
    "baldurs-gate-3": {
        "ad": "Baldur's Gate 3",
        "platformlar": {
            "PC": [
                {"kategori": "Mod", "isim": "Konsol / Script Extender", "kod": "Mod Yöneticisi"},
            ]
        },
    },
}

HILELER.update(EK_HILELER_2)
TUM_OYUNLAR_EK_KODLAR = {
    "gta-5": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük (5 Dakika)", "kod": "PAINKILLER"},
        {"kategori": "Karakter", "isim": "Can ve Zırh Doldur", "kod": "TURTLE"},
        {"kategori": "Aranma", "isim": "Aranma Seviyesini Artır", "kod": "FUGITIVE"},
        {"kategori": "Aranma", "isim": "Aranma Seviyesini Düşür", "kod": "LAWYERUP"},
        {"kategori": "Araç", "isim": "Buzzard Helikopter", "kod": "BUZZOFF"},
        {"kategori": "Araç", "isim": "Comet Spor Araba", "kod": "COMET"},
        {"kategori": "Hareket", "isim": "Hızlı Koşu", "kod": "CATCHME"},
        {"kategori": "Oyun", "isim": "Ağır Çekim Nişan", "kod": "DEADEYE"},
    ],
    "rdr-2": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük (Belirli Süre)", "kod": "You flourish before you die"},
        {"kategori": "Karakter", "isim": "Can, Dayanıklılık ve Dead Eye", "kod": "You seek more than the world offers"},
        {"kategori": "At", "isim": "At Islık Mesafesini Artır", "kod": "A simple life, a lost art"},
        {"kategori": "Silah", "isim": "Silah Seti Ekle", "kod": "Greed is American Virtue"},
        {"kategori": "Oyun", "isim": "Sarhoş Ol", "kod": "A fool on command"},
    ],
    "gta-san-andreas": [
        {"kategori": "Araç", "isim": "Tank (Rhino)", "kod": "AIWPRTON"},
        {"kategori": "Araç", "isim": "Uçan Arabalar", "kod": "CHITTYCHITTYBANGBANG"},
        {"kategori": "Araç", "isim": "Hydra Savaş Uçağı", "kod": "JUMPJET"},
        {"kategori": "Karakter", "isim": "Sınırsız Cephane", "kod": "FULLCLIP"},
        {"kategori": "Aranma", "isim": "Polis Peşine Düşmez", "kod": "AEZAKMI"},
    ],
    "gta-vice-city": [
        {"kategori": "Silah", "isim": "Silah Paketi 2", "kod": "PROFESSIONALTOOLS"},
        {"kategori": "Silah", "isim": "Silah Paketi 3", "kod": "NUTTERTOOLS"},
        {"kategori": "Araç", "isim": "Arabalar Suda Gider", "kod": "SEAWAYS"},
        {"kategori": "Araç", "isim": "Arabalar Uçar", "kod": "COMEFLYWITHME"},
        {"kategori": "Aranma", "isim": "Aranma Sıfırla", "kod": "LEAVEMEALONE"},
    ],
    "gta-iv": [
        {"kategori": "Araç", "isim": "Cognoscenti", "kod": "625-555-0142"},
        {"kategori": "Araç", "isim": "FBI Buffalo", "kod": "227-555-0175"},
        {"kategori": "Araç", "isim": "Jetmax Tekne", "kod": "938-555-0100"},
        {"kategori": "Hava", "isim": "Hava Durumunu Değiştir", "kod": "468-555-0100"},
    ],
    "the-sims-4": [
        {"kategori": "İnşaat", "isim": "Eşyaları Serbestçe Yerleştir", "kod": "bb.moveobjects on"},
        {"kategori": "İnşaat", "isim": "Gizli Eşyaları Göster", "kod": "bb.showhiddenobjects"},
        {"kategori": "Ev", "isim": "Evler Ücretsiz", "kod": "freerealestate on"},
        {"kategori": "Düzenleme", "isim": "Tam CAS Modu", "kod": "cas.fulleditmode"},
    ],
    "age-of-empires-1": [
        {"kategori": "Birim", "isim": "Lazer Adam", "kod": "PHOTON MAN"},
        {"kategori": "Birim", "isim": "Hızlı Okçu", "kod": "BIGDADDY"},
        {"kategori": "Oyun", "isim": "Anında İnşaat", "kod": "STEROIDS"},
        {"kategori": "Oyun", "isim": "Haritayı Kapat/Aç", "kod": "NO FOG"},
    ],
    "gta-3": [
        {"kategori": "Araç", "isim": "Tank (Rhino)", "kod": "GIVEUSATANK"},
        {"kategori": "Oyun", "isim": "Hızlı Oyun", "kod": "TIMEFLIESWHENYOU"},
        {"kategori": "Hava", "isim": "Güneşli Hava", "kod": "SKINCANCERTREATMENT"},
        {"kategori": "Hava", "isim": "Sisli Hava", "kod": "PEASOUP"},
    ],
    "rdr-1": [
        {"kategori": "At", "isim": "Yarış Atı Çağır", "kod": "NOW WHO PUT THAT THERE?"},
        {"kategori": "Oyun", "isim": "Aranma Seviyesini Sıfırla", "kod": "I DON'T KNOW. I FEAR I AM LOST."},
        {"kategori": "Para", "isim": "500 Dolar Ekle", "kod": "THE OLD WAYS ARE BEST"},
    ],
    "bully": [
        {"kategori": "Genel", "isim": "Ekstra Kıyafetler", "kod": "Gardırop / Görev Açılımları"},
        {"kategori": "İpucu", "isim": "Hızlı Para", "kod": "Çim Biçme / Karnaval Mini Oyunları"},
    ],
    "age-of-empires-2": [
        {"kategori": "Kaynak", "isim": "1000 Taş", "kod": "ROCK ON"},
        {"kategori": "Kaynak", "isim": "1000 Kereste", "kod": "LUMBERJACK"},
        {"kategori": "Oyun", "isim": "Tüm Haritayı Gör", "kod": "POLO"},
        {"kategori": "Birim", "isim": "Sabotajcı", "kod": "FURIOUS THE MONKEY BOY"},
    ],
    "age-of-mythology": [
        {"kategori": "Birim", "isim": "Uçan Mor Hipopotam", "kod": "WUV WOO"},
        {"kategori": "Birim", "isim": "Pegasus", "kod": "ISIS HEAR MY PLEA"},
        {"kategori": "Oyun", "isim": "Hızlı İnşaat", "kod": "DIVINE INTERVENTION"},
    ],
    "minecraft": [
        {"kategori": "Kural", "isim": "Ölünce Eşya Gitmesin", "kod": "/gamerule keepInventory true"},
        {"kategori": "Eşya", "isim": "Elmas Ver", "kod": "/give @p diamond 64"},
        {"kategori": "Işınlanma", "isim": "Koordinata Git", "kod": "/tp @p 0 100 0"},
        {"kategori": "Oyun", "isim": "Efektleri Temizle", "kod": "/effect clear @p"},
    ],
    "skyrim": [
        {"kategori": "Hareket", "isim": "Noclip", "kod": "tcl"},
        {"kategori": "Seviye", "isim": "Seviye Ayarla", "kod": "player.setlevel 50"},
        {"kategori": "Harita", "isim": "Tüm Haritayı Aç", "kod": "tmm 1"},
        {"kategori": "Oyun", "isim": "AI Kapat", "kod": "tai"},
    ],
    "fallout-4": [
        {"kategori": "Seviye", "isim": "Seviye Ekle", "kod": "player.setlevel 50"},
        {"kategori": "Envanter", "isim": "Sınırsız Ağırlık", "kod": "player.modav carryweight 10000"},
        {"kategori": "Oyun", "isim": "Görünmezlik", "kod": "tcl"},
    ],
    "fallout-new-vegas": [
        {"kategori": "Hareket", "isim": "Noclip", "kod": "tcl"},
        {"kategori": "Seviye", "isim": "Seviye Ayarla", "kod": "player.setlevel 30"},
        {"kategori": "Envanter", "isim": "Ağırlık Sınırı", "kod": "player.modav carryweight 5000"},
    ],
    "witcher-3": [
        {"kategori": "Harita", "isim": "Tüm İşaretler", "kod": "GotoBoss()"},
        {"kategori": "Karakter", "isim": "Tam Can", "kod": "heal"},
        {"kategori": "At", "isim": "Roach Dayanıklılığı", "kod": "stamina"},
    ],
    "the-sims-3": [
        {"kategori": "İhtiyaç", "isim": "İhtiyaçları Doldur", "kod": "Shift+Posta Kutusu -> Make All Happy"},
        {"kategori": "İnşaat", "isim": "Serbest Yerleştirme", "kod": "moveobjects on"},
    ],
    "warcraft-3": [
        {"kategori": "Oyun", "isim": "Harita Tam Açık", "kod": "iseedeadpeople"},
        {"kategori": "Oyun", "isim": "Hızlı Yenilgi", "kod": "allyourbasearebelongtous"},
        {"kategori": "Oyun", "isim": "Soğuma Süresiz", "kod": "thereisnospoon"},
    ],
    "starcraft": [
        {"kategori": "Oyun", "isim": "Anında Zafer", "kod": "there is no cow level"},
        {"kategori": "Oyun", "isim": "Teknolojiler Açık", "kod": "something for nothing"},
        {"kategori": "Oyun", "isim": "Hızlı İnşaat", "kod": "operation cwal"},
    ],
    "starcraft-2": [
        {"kategori": "İpucu", "isim": "Özel Harita Editörü", "kod": "Arcade / Trigger Editörü"},
        {"kategori": "İpucu", "isim": "Sandbox Test", "kod": "Custom Lobby -> Cheats"},
    ],
    "age-of-empires-3": [
        {"kategori": "Kaynak", "isim": "10.000 Yiyecek", "kod": "Sooo Good"},
        {"kategori": "Kaynak", "isim": "10.000 Odun", "kod": "Nova & Orion"},
        {"kategori": "Birim", "isim": "Özel Kamyon", "kod": "Yagyo"},
    ],
    "empire-earth": [
        {"kategori": "Oyun", "isim": "Anında Kazan", "kod": "shaftoe"},
        {"kategori": "Kaynak", "isim": "Sınırsız Kaynak", "kod": "ahoyhoy"},
    ],
    "civilization-6": [
        {"kategori": "İpucu", "isim": "FireTuner Konsolu", "kod": "SDK / Tuner Paneli"},
        {"kategori": "İpucu", "isim": "Harita Tohumu", "kod": "Advanced Setup -> Seed"},
    ],
    "cities-skylines": [
        {"kategori": "İpucu", "isim": "Gelişmiş Araçlar", "kod": "Move It / Anarchy Modları"},
        {"kategori": "İpucu", "isim": "Tüm Dönüm Noktaları", "kod": "Unlock All Modu"},
    ],
    "sims-2": [
        {"kategori": "İnşaat", "isim": "Duvar Açısı", "kod": "boolProp allow45DegreeAngleOfRotation true"},
        {"kategori": "Genel", "isim": "Hile Konsolu", "kod": "Ctrl + Shift + C"},
    ],
    "mafia-1": [
        {"kategori": "İpucu", "isim": "Free Ride Extreme", "kod": "Serbest Mod Görevleri"},
        {"kategori": "İpucu", "isim": "Araç Koleksiyonu", "kod": "Lucas Bertone Görevleri"},
    ],
    "mafia-2": [
        {"kategori": "İpucu", "isim": "Kıyafet & Araç", "kod": "Garaj / DLC Paketleri"},
        {"kategori": "İpucu", "isim": "Koleksiyonlar", "kod": "Aranan Posterler & Dergiler"},
    ],
    "sleeping-dogs": [
        {"kategori": "İpucu", "isim": "Altın Statü", "kod": "Jade Statues (Tapınaklar)"},
        {"kategori": "İpucu", "isim": "Para Kasma", "kod": "Kamera Dövüş Kulübü"},
    ],
    "saints-row-4": [
        {"kategori": "Güç", "isim": "Süper Hız", "kod": "vroom"},
        {"kategori": "Hava", "isim": "Zamanı Değiştir", "kod": "time"},
    ],
    "just-cause-3": [
        {"kategori": "İpucu", "isim": "Wingsuit Geliştirme", "kod": "Di Ravello Teypleri & Tapelar"},
        {"kategori": "İpucu", "isim": "Askeri Üsler", "kod": "Rebel Drop Kredileri"},
    ],
    "watch-dogs-2": [
        {"kategori": "İpucu", "isim": "Takipçi Kasma", "kod": "DedSec Etkinlikleri"},
        {"kategori": "İpucu", "isim": "Gizli Para", "kod": "Harita Çantaları"},
    ],
    "cyberpunk-2077": [
        {"kategori": "Konsol", "isim": "Seviye Ekle", "kod": "Game.AddToInventory(\"Items.PerkPoint\", 10)"},
        {"kategori": "Konsol", "isim": "Tamir / Can", "kod": "Player.SetHealth(1000)"},
    ],
    "oblivion": [
        {"kategori": "Hareket", "isim": "Noclip", "kod": "tcl"},
        {"kategori": "Harita", "isim": "Tüm Harita", "kod": "tmm 1"},
    ],
    "morrowind": [
        {"kategori": "Hareket", "isim": "Uçma", "kod": "tcl"},
        {"kategori": "Karakter", "isim": "Hız Artır", "kod": "player->setSpeed 200"},
    ],
    "dragon-age-inquisition": [
        {"kategori": "İpucu", "isim": "Etki Puanı", "kod": "War Table / Rifts"},
        {"kategori": "İpucu", "isim": "Altın Kasma", "kod": "Tier 3 Malzeme Satışı"},
    ],
    "mass-effect-2": [
        {"kategori": "İpucu", "isim": "Kaynak Tarama", "kod": "Zengin Gezegenler"},
        {"kategori": "İpucu", "isim": "Sadakat Görevleri", "kod": "Ekip Yükseltmeleri"},
    ],
    "doom-eternal": [
        {"kategori": "İpucu", "isim": "Sentinel Crystal", "kod": "Can / Zırh / Cephane"},
        {"kategori": "İpucu", "isim": "Slayer Gates", "kod": "Unmaykr Anahtarı"},
    ],
    "half-life-2": [
        {"kategori": "Hareket", "isim": "Noclip", "kod": "noclip"},
        {"kategori": "Eşya", "isim": "Gravity Gun Gücü", "kod": "physcannon_mega_enabled 1"},
    ],
    "half-life-1": [
        {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "/impulse 101"},
        {"kategori": "Hareket", "isim": "Noclip", "kod": "/noclip"},
    ],
    "portal-2": [
        {"kategori": "Bölüm", "isim": "Harita Değiştir", "kod": "map sp_a2_bts5"},
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "god"},
    ],
    "counter-strike-16": [
        {"kategori": "Bot", "isim": "Bot Ekle", "kod": "bot_add_t / bot_add_ct"},
        {"kategori": "Para", "isim": "Başlangıç Parası", "kod": "mp_startmoney 16000"},
    ],
    "terraria": [
        {"kategori": "İpucu", "isim": "Hızlı Maden", "kod": "Mining Potion + Spelunker"},
        {"kategori": "İpucu", "isim": "Boss Hazırlığı", "kod": "Arena + Campfire"},
    ],
    "stardew-valley": [
        {"kategori": "İpucu", "isim": "Hızlı Enerji", "kod": "Spa / Yemek Tarifleri"},
        {"kategori": "İpucu", "isim": "İlişki Puanı", "kod": "Haftalık 2 Hediye"},
    ],
    "factorio": [
        {"kategori": "Konsol", "isim": "Hızlı Araştırma", "kod": "/c game.player.force.research_all_technologies()"},
        {"kategori": "Konsol", "isim": "Gündüz Yap", "kod": "/c game.surfaces[1].daytime = 0"},
    ],
    "rimworld": [
        {"kategori": "İpucu", "isim": "Senaryo Editörü", "kod": "Scenario Editor"},
        {"kategori": "İpucu", "isim": "Koloni Kayıtları", "kod": "Save Dosyası Yedeği"},
    ],
    "total-war-rome-2": [
        {"kategori": "İpucu", "isim": "Kamu Düzeni", "kod": "Tapınak & Garnizon"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Ticaret Anlaşmaları"},
    ],
    "mount-and-blade-warband": [
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "Ctrl + H"},
        {"kategori": "XP", "isim": "XP Ekle", "kod": "Ctrl + X (Karakter Ekranı)"},
    ],
    "mount-and-blade-2": [
        {"kategori": "Konsol", "isim": "Altın Ekle", "kod": "campaign.add_gold_to_hero 100000"},
        {"kategori": "Konsol", "isim": "Nüfuz Ekle", "kod": "campaign.add_influence 500"},
    ],
    "need-for-speed-most-wanted": [
        {"kategori": "Araç", "isim": "Castrol Ford GT (Bonus)", "kod": "castrol"},
        {"kategori": "İpucu", "isim": "Bounty Kasma", "kod": "Milestone & Pursuit Breakers"},
    ],
    "need-for-speed-underground-2": [
        {"kategori": "İpucu", "isim": "Gizli Yarışlar", "kod": "SMS / Harita İkonları"},
        {"kategori": "İpucu", "isim": "Görsel Yıldız", "kod": "DVD Kapak Çekimleri"},
    ],
    "need-for-speed-carbon": [
        {"kategori": "İpucu", "isim": "Kanyon Düellosu", "kod": "Drafting & Drift"},
        {"kategori": "İpucu", "isim": "Araç Sınıfları", "kod": "Exotic / Muscle / Tuner"},
    ],
    "far-cry-3": [
        {"kategori": "İpucu", "isim": "İmza Silahlar", "kod": "Relic Toplama"},
        {"kategori": "İpucu", "isim": "Avcılık", "kod": "Bait + Tüfek"},
    ],
    "far-cry-5": [
        {"kategori": "İpucu", "isim": "Prepper Stashes", "kod": "Perk Dergileri"},
        {"kategori": "İpucu", "isim": "Direniş Puanı", "kod": "Bölge Görevleri"},
    ],
    "assassins-creed-2": [
        {"kategori": "İpucu", "isim": "Villa Geliri", "kod": "Monteriggioni Yenileme"},
        {"kategori": "İpucu", "isim": "Tüyler", "kod": "Auditore Pelerini"},
    ],
    "assassins-creed-brotherhood": [
        {"kategori": "İpucu", "isim": "Suikastçı Loncası", "kod": "Kontrat Görevleri"},
        {"kategori": "İpucu", "isim": "Banka Geliri", "kod": "Roma Dükkanları"},
    ],
    "batman-arkham-city": [
        {"kategori": "İpucu", "isim": "Riddler Trofileri", "kod": "Riddler Informants"},
        {"kategori": "İpucu", "isim": "Kombo Çarpanı", "kod": "Gadget Varyasyonu"},
    ],
    "borderlands-2": [
        {"kategori": "İpucu", "isim": "Altın Anahtar", "kod": "Sanctuary Sandığı"},
        {"kategori": "İpucu", "isim": "UVHM", "kod": "Slag Hasar Çarpanı"},
    ],
    "bioshock-infinite": [
        {"kategori": "İpucu", "isim": "Infusion", "kod": "Can / Kalkan / Salt"},
        {"kategori": "İpucu", "isim": "Vigor Kombo", "kod": "Shock Jockey + Bucking Bronco"},
    ],
    "dishonored": [
        {"kategori": "İpucu", "isim": "Rune & Bonecharm", "kod": "Heart Takibi"},
        {"kategori": "İpucu", "isim": "Low Chaos", "kod": "Non-Lethal Taktik"},
    ],
    "deus-ex-human-revolution": [
        {"kategori": "İpucu", "isim": "Praxis Kit", "kod": "LIMB Klinikleri"},
        {"kategori": "İpucu", "isim": "Hack", "kod": "Nuke / Stop Worms"},
    ],
    "max-payne-2": [
        {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "coder"},
        {"kategori": "Oyun", "isim": "Mermi Zamanı", "kod": "Bullet Time"},
    ],
    "max-payne-3": [
        {"kategori": "İpucu", "isim": "Altın Silah Parçaları", "kod": "Bölüm Taraması"},
        {"kategori": "İpucu", "isim": "Last Man Standing", "kod": "Painkiller Stoku"},
    ],
    "hitman-blood-money": [
        {"kategori": "İpucu", "isim": "Silent Assassin", "kod": "Kıyafet & Kaza"},
        {"kategori": "İpucu", "isim": "Silah Kasası", "kod": "Görev Bonusları"},
    ],
    "left-4-dead-2": [
        {"kategori": "Konsol", "isim": "Cephaneyi Doldur", "kod": "give ammo"},
        {"kategori": "Konsol", "isim": "Tank Çağır", "kod": "z_spawn tank"},
    ],
    "team-fortress-2": [
        {"kategori": "Konsol", "isim": "Bot Doldur", "kod": "tf_bot_add 6"},
        {"kategori": "Konsol", "isim": "Kritik Vuruş", "kod": "addcond 11"},
    ],
    "garrys-mod": [
        {"kategori": "Konsol", "isim": "İstediğin Varlığı Sil", "kod": "ent_remove"},
        {"kategori": "Konsol", "isim": "Zaman Ölçeği", "kod": "host_timescale 0.5"},
    ],
    "subnautica": [
        {"kategori": "Konsol", "isim": "FPS Göster", "kod": "fps"},
        {"kategori": "Konsol", "isim": "Gece/Gündüz", "kod": "day"},
    ],
    "the-forest": [
        {"kategori": "İnşaat", "isim": "Ağaçları Yenile", "kod": "regrowmode"},
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "godmode on"},
    ],
    "valheim": [
        {"kategori": "Konsol", "isim": "Hayalet Modu", "kod": "ghost"},
        {"kategori": "Konsol", "isim": "Hava Durumu", "kod": "env clear"},
    ],
    "terraria-tmod": [
        {"kategori": "Konsol", "isim": "Akıl Sağlığı", "kod": "c_sethealth(200)"},
        {"kategori": "Konsol", "isim": "Eşya Çağır", "kod": "c_spawn(\"goldnugget\", 40)"},
    ],
    "dont-starve": [
        {"kategori": "İpucu", "isim": "Kış Hazırlığı", "kod": "Thermal Stone + Tüy Şapka"},
        {"kategori": "İpucu", "isim": "Hızlı Kaynak", "kod": "Pig King Takası"},
    ],
    "project-zomboid": [
        {"kategori": "İpucu", "isim": "Sandbox Ayarları", "kod": "Loot Respawn / XP Çarpanı"},
        {"kategori": "İpucu", "isim": "Güvenli Üs", "kod": "Çarşaflar & Barikat"},
    ],
    "state-of-decay-2": [
        {"kategori": "İpucu", "isim": "Influence Kasma", "kod": "Infestation Temizliği"},
        {"kategori": "İpucu", "isim": "Outpost", "kod": "Yakıt & Malzeme"},
    ],
    "dying-light": [
        {"kategori": "İpucu", "isim": "Legend Seviyesi", "kod": "DROPs Teslimatı"},
        {"kategori": "İpucu", "isim": "Gece XP", "kod": "Çift XP Bonusu"},
    ],
    "control": [
        {"kategori": "İpucu", "isim": "Launch Gücü", "kod": "Energy Recovery Modları"},
        {"kategori": "İpucu", "isim": "Control Points", "kod": "Hızlı Seyahat"},
    ],
    "alan-wake-2": [
        {"kategori": "İpucu", "isim": "Lunchbox", "kod": "Manuscript Sayfaları"},
        {"kategori": "İpucu", "isim": "Silah Yükseltme", "kod": "Charm & Word of Power"},
    ],
    "resident-evil-4-remake": [
        {"kategori": "İpucu", "isim": "S+ Rank", "kod": "Bonus Silahlar"},
        {"kategori": "İpucu", "isim": "Spinel Takası", "kod": "Tüccar Görevleri"},
    ],
    "metal-gear-solid-v": [
        {"kategori": "İpucu", "isim": "FOB", "kod": "GMP & Kaynak"},
        {"kategori": "İpucu", "isim": "S-Rank", "kod": "Gizlilik & Hız"},
    ],
    "xcom-2": [
        {"kategori": "Konsol", "isim": "Görev Bitir", "kod": "PowerUp"},
        {"kategori": "Konsol", "isim": "Asker Terfi", "kod": "LevelUpSoldier"},
    ],
    "crusader-kings-3": [
        {"kategori": "Konsol", "isim": "Altın Ekle", "kod": "gold 5000"},
        {"kategori": "Konsol", "isim": "Prestij Ekle", "kod": "prestige 2000"},
    ],
    "europa-universalis-4": [
        {"kategori": "Konsol", "isim": "Monarşi Puanı", "kod": "adm 500"},
        {"kategori": "Konsol", "isim": "Askeri Puan", "kod": "mil 500"},
    ],
    "hearts-of-iron-4": [
        {"kategori": "Konsol", "isim": "Komuta Gücü", "kod": "cp 100"},
        {"kategori": "Konsol", "isim": "Hızlı İnşaat", "kod": "ic"},
    ],
    "stellaris": [
        {"kategori": "Konsol", "isim": "Araştırma", "kod": "research_all_technologies"},
        {"kategori": "Konsol", "isim": "Birlik", "kod": "unity 10000"},
    ],
    "football-manager-24": [
        {"kategori": "İpucu", "isim": "Genç Yetenek", "kod": "Scouting & Wonderkids"},
        {"kategori": "İpucu", "isim": "Maaş Bütçesi", "kod": "Transfer Ayarlama"},
    ],
    "fifa-career": [
        {"kategori": "İpucu", "isim": "Genç Akademi", "kod": "Scout Talimatları"},
        {"kategori": "İpucu", "isim": "Serbest Oyuncular", "kod": "Sezon Başı Transfer"},
    ],
    "pes-6": [
        {"kategori": "İpucu", "isim": "Master League", "kod": "Genç Oyuncu Gelişimi"},
        {"kategori": "İpucu", "isim": "Klasik Takımlar", "kod": "PES Shop"},
    ],
    "rocket-league": [
        {"kategori": "İpucu", "isim": "Eğitim", "kod": "Custom Training Paketleri"},
        {"kategori": "İpucu", "isim": "Kamera", "kod": "Ball Cam"},
    ],
    "trackmania": [
        {"kategori": "İpucu", "isim": "Madalya", "kod": "Ghost Replay Analizi"},
        {"kategori": "İpucu", "isim": "Pist Tasarımı", "kod": "Validation"},
    ],
    "euro-truck-simulator-2": [
        {"kategori": "Konsol", "isim": "Konsol Tuşu", "kod": "é veya ~ (Config ayarı)"},
        {"kategori": "İpucu", "isim": "Hızlı Kredi", "kod": "Banka Kredisi + Garaj"},
    ],
    "american-truck-simulator": [
        {"kategori": "İpucu", "isim": "Harita Keşfi", "kod": "Serbest Kamera + F9"},
        {"kategori": "İpucu", "isim": "Şoför Kadrosu", "kod": "Garaj Genişletme"},
    ],
    "farming-simulator-22": [
        {"kategori": "İpucu", "isim": "Hızlı Hasat", "kod": "Kontrat Görevleri"},
        {"kategori": "İpucu", "isim": "Üretim Zinciri", "kod": "Sera & Bakery"},
    ],
    "sims-1": [
        {"kategori": "İnşaat", "isim": "Move Objects", "kod": "move_objects on"},
        {"kategori": "Oyun", "isim": "Hız", "kod": "sim_speed -1000"},
    ],
    "rollercoaster-tycoon-2": [
        {"kategori": "İpucu", "isim": "Park Puanı", "kod": "Temizlik & Eğlence"},
        {"kategori": "İpucu", "isim": "Senaryo", "kod": "Kredi Yönetimi"},
    ],
    "zoo-tycoon-2": [
        {"kategori": "İpucu", "isim": "Hayvan Mutluluğu", "kod": "Biyom Uyumu"},
        {"kategori": "İpucu", "isim": "Ünlü Ziyaretçi", "kod": "5 Yıldız Park"},
    ],
    "stronghold-crusader": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Bira & Ekmek Dengesi"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Hendek + Okçu Kulesi"},
    ],
    "command-and-conquer-generals": [
        {"kategori": "İpucu", "isim": "General Points", "kod": "Düşman Birimi İmhası"},
        {"kategori": "İpucu", "isim": "Kaynak", "kod": "Supply Center"},
    ],
    "heroes-of-might-and-magic-3": [
        {"kategori": "Oyun", "isim": "Tüm Büyüler", "kod": "nwccastle"},
        {"kategori": "Hareket", "isim": "Sınırsız Hareket", "kod": "nwcagents"},
    ],
    "diablo-2": [
        {"kategori": "İpucu", "isim": "MF Kasma", "kod": "Boss Run"},
        {"kategori": "İpucu", "isim": "Rune", "kod": "Countess Koşusu"},
    ],
    "baldurs-gate-3": [
        {"kategori": "İpucu", "isim": "İlham", "kod": "Arka Plan Seçimi"},
        {"kategori": "İpucu", "isim": "Kısa Dinlenme", "kod": "Bard Şarkısı"},
    ],
}

for slug, yeni_kodlar in TUM_OYUNLAR_EK_KODLAR.items():
    if slug in HILELER and "PC" in HILELER[slug]["platformlar"]:
        HILELER[slug]["platformlar"]["PC"].extend(yeni_kodlar)
TUM_OYUNLAR_FAZLA_KODLAR = {
    "gta-5": [
        {"kategori": "Araç", "isim": "Sanchez Motor", "kod": "OFFROAD"},
        {"kategori": "Araç", "isim": "Stunt Uçağı", "kod": "BARNSTORM"},
        {"kategori": "Hava", "isim": "Hava Durumunu Değiştir", "kod": "MAKEITRAIN"},
        {"kategori": "Oyun", "isim": "Kaygan Araçlar", "kod": "SNOWDAY"},
        {"kategori": "Karakter", "isim": "Özel Yetenek Doldur", "kod": "POWERUP"},
    ],
    "rdr-2": [
        {"kategori": "Harita", "isim": "Tam Haritayı Aç", "kod": "You long for sight and see nothing"},
        {"kategori": "Kamp", "isim": "Kamp Malzemeleri", "kod": "The bounty of this world"},
        {"kategori": "Onur", "isim": "Onur Seviyesini Artır", "kod": "Virtue unearned is not virtue"},
        {"kategori": "Silah", "isim": "Cephane Doldur", "kod": "Abundance is the dullest desire"},
    ],
    "gta-san-andreas": [
        {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "LXGIWYL"},
        {"kategori": "Silah", "isim": "Silah Paketi 2", "kod": "PROFESSIONALSKIT"},
        {"kategori": "Silah", "isim": "Silah Paketi 3", "kod": "UZUMYMW"},
        {"kategori": "Karakter", "isim": "Sınırsız Can", "kod": "BAGUVIX"},
        {"kategori": "Araç", "isim": "Jetpack", "kod": "ROCKETMAN"},
    ],
    "gta-vice-city": [
        {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "THUGSTOOLS"},
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "ASPIRINE"},
        {"kategori": "Zırh", "isim": "Zırh Doldur", "kod": "PRECIOUSPROTECTION"},
        {"kategori": "Araç", "isim": "Tank (Rhino)", "kod": "PANZER"},
    ],
    "gta-iv": [
        {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "486-555-0100"},
        {"kategori": "Karakter", "isim": "Can ve Zırh", "kod": "362-555-0100"},
        {"kategori": "Aranma", "isim": "Aranmayı Kaldır", "kod": "267-555-0100"},
        {"kategori": "Araç", "isim": "Annihilator Helikopter", "kod": "359-555-0100"},
    ],
    "the-sims-4": [
        {"kategori": "Para", "isim": "50.000 Simoleon", "kod": "motherlode"},
        {"kategori": "Para", "isim": "1.000 Simoleon", "kod": "kaching"},
        {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "testingcheats true"},
        {"kategori": "İhtiyaç", "isim": "İhtiyaçları Doldur (Shift)", "kod": "Make Happy"},
    ],
    "age-of-empires-1": [
        {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "COINAGE"},
        {"kategori": "Kaynak", "isim": "1000 Yiyecek", "kod": "PEPPERONI PIZZA"},
        {"kategori": "Birim", "isim": "Araba (Hızlı)", "kod": "POW"},
        {"kategori": "Oyun", "isim": "Anında Yenilgi", "kod": "RESIGN"},
    ],
    "gta-3": [
        {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "GUNSGUNSGUN"},
        {"kategori": "Karakter", "isim": "Tam Can", "kod": "GESUNDHEIT"},
        {"kategori": "Zırh", "isim": "Tam Zırh", "kod": "TURTOISE"},
        {"kategori": "Para", "isim": "Para Ekle", "kod": "IFIWEREARICHMAN"},
    ],
    "rdr-1": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "THE ROOT OF ALL EVIL, WE THANK YOU!"},
        {"kategori": "Silah", "isim": "Silah Seti", "kod": "IT'S MY CONSTITUTIONAL RIGHT"},
        {"kategori": "At", "isim": "At Çağır", "kod": "BEASTS AND MAN TOGETHER"},
    ],
    "bully": [
        {"kategori": "İpucu", "isim": "Bisiklet Hızı", "kod": "BMX Yükseltmeleri"},
        {"kategori": "İpucu", "isim": "Ders Avantajı", "kod": "Sınıf Mini Oyunları"},
        {"kategori": "İpucu", "isim": "Bilet / Eşya", "kod": "Karnaval Ödülleri"},
    ],
    "age-of-empires-2": [
        {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "ROBIN HOOD"},
        {"kategori": "Kaynak", "isim": "1000 Yiyecek", "kod": "CHEESE STEAK JIMMY'S"},
        {"kategori": "Birim", "isim": "Kobra Araba", "kod": "HOW DO YOU TURN THIS ON"},
        {"kategori": "Oyun", "isim": "Savaş Sisi Kapat", "kod": "MARCO"},
    ],
    "age-of-mythology": [
        {"kategori": "Kaynak", "isim": "1000 Tüm Kaynak", "kod": "TROJAN HORSE FOR SALE"},
        {"kategori": "Birim", "isim": "Lazer Ayı", "kod": "O CANADA"},
        {"kategori": "Oyun", "isim": "Haritayı Göster", "kod": "LAY OF THE LAND"},
    ],
    "minecraft": [
        {"kategori": "Mod", "isim": "Yaratıcı Mod", "kod": "/gamemode creative"},
        {"kategori": "Mod", "isim": "Hayatta Kalma", "kod": "/gamemode survival"},
        {"kategori": "Zaman", "isim": "Gündüz Yap", "kod": "/time set day"},
        {"kategori": "Hava", "isim": "Hava Açık", "kod": "/weather clear"},
    ],
    "skyrim": [
        {"kategori": "Para", "isim": "Altın Ekle", "kod": "player.additem f 10000"},
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "player.modav health 1000"},
        {"kategori": "Eşya", "isim": "Ejderha Kemiği", "kod": "player.additem 0003ada4 10"},
    ],
    "fallout-4": [
        {"kategori": "Para", "isim": "Kapak Ekle", "kod": "player.additem 0000000f 5000"},
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "tgm"},
        {"kategori": "Eşya", "isim": "Stimpack", "kod": "player.additem 00023736 25"},
    ],
    "fallout-new-vegas": [
        {"kategori": "Karakter", "isim": "Tanrı Modu", "kod": "tgm"},
        {"kategori": "Para", "isim": "Kapak Ekle", "kod": "player.additem 0000000f 5000"},
        {"kategori": "Harita", "isim": "Tüm Yerler", "kod": "tmm 1"},
    ],
    "witcher-3": [
        {"kategori": "Para", "isim": "Kron Ekle", "kod": "addmoney(10000)"},
        {"kategori": "Seviye", "isim": "Seviye Atla", "kod": "levelup"},
        {"kategori": "Eşya", "isim": "Tamir Kiti", "kod": "additem('Repairkit', 10)"},
    ],
    "the-sims-3": [
        {"kategori": "Para", "isim": "50.000 Simoleon", "kod": "motherlode"},
        {"kategori": "Para", "isim": "10.000 Simoleon", "kod": "kaching"},
        {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "testingcheatsenabled true"},
    ],
    "warcraft-3": [
        {"kategori": "Kaynak", "isim": "Altın ve Kereste", "kod": "greedisgood 5000"},
        {"kategori": "Oyun", "isim": "Anında Zafer", "kod": "twilights hammer"},
        {"kategori": "Oyun", "isim": "Ölümsüzlük", "kod": "whosyourdaddy"},
    ],
    "starcraft": [
        {"kategori": "Kaynak", "isim": "Mineraller ve Gaz", "kod": "show me the money"},
        {"kategori": "Oyun", "isim": "Savaş Sisi Kapat", "kod": "black sheep wall"},
        {"kategori": "Oyun", "isim": "Enerji Sınırsız", "kod": "the gathering"},
    ],
    "starcraft-2": [
        {"kategori": "İpucu", "isim": "Komutan Seviyesi", "kod": "Co-op Günlük Görevler"},
        {"kategori": "İpucu", "isim": "Mikro Antrenman", "kod": "Custom Extension Mods"},
    ],
    "age-of-empires-3": [
        {"kategori": "Kaynak", "isim": "10.000 Altın", "kod": "Medium Rare Please"},
        {"kategori": "Birim", "isim": "Canavar Kamyon", "kod": "Tuck Tuck Tuck"},
        {"kategori": "Oyun", "isim": "Harita Açık", "kod": "X marks the spot"},
    ],
    "empire-earth": [
        {"kategori": "Kaynak", "isim": "Kaynak Ekle", "kod": "epoch"},
        {"kategori": "Oyun", "isim": "Birim Gücü", "kod": "convert"},
    ],
    "civilization-6": [
        {"kategori": "İpucu", "isim": "Altın Dengesi", "kod": "Ticaret Rotaları + Liman"},
        {"kategori": "İpucu", "isim": "Bilim Hızı", "kod": "Kampüs Komşuluk Bonusu"},
    ],
    "cities-skylines": [
        {"kategori": "İpucu", "isim": "Trafik Akışı", "kod": "Kavşak & Toplu Taşıma"},
        {"kategori": "İpucu", "isim": "Bütçe Denge", "kod": "Vergi Dilimleri"},
    ],
    "sims-2": [
        {"kategori": "Para", "isim": "50.000 Simoleon", "kod": "motherlode"},
        {"kategori": "Para", "isim": "1.000 Simoleon", "kod": "kaching"},
        {"kategori": "Oyun", "isim": "Yaşlanmayı Kapat", "kod": "aging off"},
    ],
    "mafia-1": [
        {"kategori": "İpucu", "isim": "Silah Çantası", "kod": "Lucas Görevleri"},
        {"kategori": "İpucu", "isim": "Hız Sınırı", "kod": "Cruise Control"},
    ],
    "mafia-2": [
        {"kategori": "İpucu", "isim": "Para Kasma", "kod": "Derek Araç Teslimatı"},
        {"kategori": "İpucu", "isim": "Polis Takibi", "kod": "Kıyafet & Plaka Değiştirme"},
    ],
    "sleeping-dogs": [
        {"kategori": "İpucu", "isim": "Triad XP", "kod": "Çevresel Finisher"},
        {"kategori": "İpucu", "isim": "Sağlık Kıyafeti", "kod": "Jade Set"},
    ],
    "saints-row-4": [
        {"kategori": "Güç", "isim": "Süper Zıplama", "kod": "superjump"},
        {"kategori": "Karakter", "isim": "Tam Can", "kod": "repair"},
        {"kategori": "Hava", "isim": "Fırtına", "kod": "storm"},
    ],
    "just-cause-3": [
        {"kategori": "İpucu", "isim": "Grapple Gücü", "kod": "Gear Mod Görevleri"},
        {"kategori": "İpucu", "isim": "Hızlı Kaçış", "kod": "Rebel Drop Araç"},
    ],
    "watch-dogs-2": [
        {"kategori": "İpucu", "isim": "Gizli Botnet", "kod": "Research Yükseltmesi"},
        {"kategori": "İpucu", "isim": "Drone Keşfi", "kod": "Quadcopter"},
    ],
    "cyberpunk-2077": [
        {"kategori": "Konsol", "isim": "Para Ekle", "kod": "Game.AddToInventory(\"Items.money\", 50000)"},
        {"kategori": "Konsol", "isim": "Hızlı Seyahat", "kod": "Data Term Terminaller"},
    ],
    "oblivion": [
        {"kategori": "Para", "isim": "Altın Ekle", "kod": "player.additem f 5000"},
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "player.modav health 500"},
    ],
    "morrowind": [
        {"kategori": "Para", "isim": "Altın Ekle", "kod": "Player->AddItem \"Gold_001\" 5000"},
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "Player->SetHealth 500"},
    ],
    "dragon-age-inquisition": [
        {"kategori": "İpucu", "isim": "Malzeme Çiftleme", "kod": "Val Royeaux Satıcı"},
        {"kategori": "İpucu", "isim": "Focus Dolumu", "kod": "Rift Kapatma"},
    ],
    "mass-effect-2": [
        {"kategori": "İpucu", "isim": "Paragon / Renegade", "kod": "Konuşma Kontrolleri"},
        {"kategori": "İpucu", "isim": "Kalkan Kırma", "kod": "Overload + Warp"},
    ],
    "doom-eternal": [
        {"kategori": "İpucu", "isim": "Ekstra Can", "kod": "1-UP Toplama"},
        {"kategori": "İpucu", "isim": "Ustalık", "kod": "Weapon Mastery Token"},
    ],
    "half-life-2": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "god"},
        {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "impulse 101"},
        {"kategori": "Eşya", "isim": "Cephaneyi Doldur", "kod": "givecurrentammo"},
    ],
    "half-life-1": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "/god"},
        {"kategori": "Eşya", "isim": "Medkit", "kod": "/give item_healthkit"},
    ],
    "portal-2": [
        {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "sv_cheats 1"},
        {"kategori": "Hareket", "isim": "Noclip", "kod": "noclip"},
    ],
    "counter-strike-16": [
        {"kategori": "Oyun", "isim": "Yerçekimi", "kod": "sv_gravity 200"},
        {"kategori": "Oyun", "isim": "Hızlı Koşu", "kod": "sv_maxspeed 600"},
    ],
    "terraria": [
        {"kategori": "İpucu", "isim": "Ev Uygunluğu", "kod": "Masa + Sandalye + Işık"},
        {"kategori": "İpucu", "isim": "Mana Artırma", "kod": "Mana Crystal"},
    ],
    "stardew-valley": [
        {"kategori": "İpucu", "isim": "Pasif Gelir", "kod": "Keg / Preserves Jar"},
        {"kategori": "İpucu", "isim": "Mağara İnişi", "kod": "Staircase"},
    ],
    "factorio": [
        {"kategori": "Konsol", "isim": "Eşya Ekle", "kod": "/c game.player.insert{name=\"iron-plate\", count=200}"},
        {"kategori": "Konsol", "isim": "Hız", "kod": "/c game.speed = 2"},
    ],
    "rimworld": [
        {"kategori": "İpucu", "isim": "Modül Düzeni", "kod": "Depo & Atölye Yakınlığı"},
        {"kategori": "İpucu", "isim": "Moral", "kod": "Heykel & Güzel Oda"},
    ],
    "total-war-rome-2": [
        {"kategori": "İpucu", "isim": "Gıda Dengesi", "kod": "Tarım Eyaleti"},
        {"kategori": "İpucu", "isim": "Bölge Kontrolü", "kod": "Lejyon Takviyesi"},
    ],
    "mount-and-blade-warband": [
        {"kategori": "Harita", "isim": "Işınlanma", "kod": "Ctrl + Sol Tık (Hile Açık)"},
        {"kategori": "Para", "isim": "Dinar Ekle", "kod": "Ctrl + X (Envanter)"},
    ],
    "mount-and-blade-2": [
        {"kategori": "Konsol", "isim": "Asker Ekle", "kod": "campaign.give_troops Imperial_Legionary 20"},
        {"kategori": "Konsol", "isim": "At Ekle", "kod": "campaign.give_item war_horse"},
    ],
    "need-for-speed-most-wanted": [
        {"kategori": "Araç", "isim": "Burger King Challenge", "kod": "burgerking"},
        {"kategori": "İpucu", "isim": "Polis Kaçışı", "kod": "Hideout / Pursuit Breaker"},
    ],
    "need-for-speed-underground-2": [
        {"kategori": "İpucu", "isim": "Dyno Ayarı", "kod": "Turbo & Aktarım"},
        {"kategori": "İpucu", "isim": "Gizli Mağaza", "kod": "Harita Kilitleri"},
    ],
    "need-for-speed-carbon": [
        {"kategori": "İpucu", "isim": "Blocker Rolü", "kod": "Rakibi Yavaşlatma"},
        {"kategori": "İpucu", "isim": "Scout Rolü", "kod": "Kısayol Gösterimi"},
    ],
    "far-cry-3": [
        {"kategori": "İpucu", "isim": "Çanta Büyütme", "kod": "Hayvan Derisi Avı"},
        {"kategori": "İpucu", "isim": "Gizli Sızma", "kod": "Kamera Devre Dışı"},
    ],
    "far-cry-5": [
        {"kategori": "İpucu", "isim": "Para Kasma", "kod": "Balıkçılık & Avcılık"},
        {"kategori": "İpucu", "isim": "Uzmanlar", "kod": "Boomer & Grace"},
    ],
    "assassins-creed-2": [
        {"kategori": "İpucu", "isim": "Hızlı Para", "kod": "Sandık & Hazine Haritaları"},
        {"kategori": "İpucu", "isim": "Kontra Saldırı", "kod": "Hidden Blade Zamanlama"},
    ],
    "assassins-creed-brotherhood": [
        {"kategori": "İpucu", "isim": "Borgia Kuleleri", "kod": "Yakın Kule Yakma"},
        {"kategori": "İpucu", "isim": "Da Vinci Makineleri", "kod": "Görev Tamamlama"},
    ],
    "batman-arkham-city": [
        {"kategori": "İpucu", "isim": "Detective Vision", "kod": "İz & Zayıf Nokta"},
        {"kategori": "İpucu", "isim": "Hızlı Kaçış", "kod": "Grapple Boost"},
    ],
    "borderlands-2": [
        {"kategori": "İpucu", "isim": "Badass Rank", "kod": "Mücadele Tamamlama"},
        {"kategori": "İpucu", "isim": "Boss Farm", "kod": "Save & Quit"},
    ],
    "bioshock-infinite": [
        {"kategori": "İpucu", "isim": "Gear Seti", "kod": "Yakın Dövüş / Salt"},
        {"kategori": "İpucu", "isim": "Tear Kullanımı", "kod": "Siper & Taret"},
    ],
    "dishonored": [
        {"kategori": "İpucu", "isim": "Blink Mesafe", "kod": "Yüksek Nokta Kullanımı"},
        {"kategori": "İpucu", "isim": "Uyku Dartı", "kod": "Sessiz Temizlik"},
    ],
    "deus-ex-human-revolution": [
        {"kategori": "İpucu", "isim": "Enerji Hücresi", "kod": "Yiyecek / Bar Doldurma"},
        {"kategori": "İpucu", "isim": "Havalandırma", "kod": "Alternatif Rota"},
    ],
    "max-payne-2": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "god"},
        {"kategori": "Oyun", "isim": "Dead Man Walking", "kod": "Ekstra Mod"},
    ],
    "max-payne-3": [
        {"kategori": "İpucu", "isim": "Shootdodge", "kod": "Siperden Atlama"},
        {"kategori": "İpucu", "isim": "Clue Toplama", "kod": "Bölüm Araması"},
    ],
    "hitman-blood-money": [
        {"kategori": "İpucu", "isim": "Rüşvet", "kod": "Notoriety Düşürme"},
        {"kategori": "İpucu", "isim": "Silah Yükseltme", "kod": "Görev Arası Atölye"},
    ],
    "left-4-dead-2": [
        {"kategori": "Konsol", "isim": "Can Doldur", "kod": "give health"},
        {"kategori": "Konsol", "isim": "Sürü Çağır", "kod": "z_spawn mob"},
    ],
    "team-fortress-2": [
        {"kategori": "Konsol", "isim": "Cephaneyi Doldur", "kod": "impulse 101"},
        {"kategori": "Konsol", "isim": "Botları Kaldır", "kod": "tf_bot_kick all"},
    ],
    "garrys-mod": [
        {"kategori": "Konsol", "isim": "Can Doldur", "kod": "impulse 101"},
        {"kategori": "Konsol", "isim": "Fizik Dondur", "kod": "physgun_wheelspeed 50"},
    ],
    "subnautica": [
        {"kategori": "Konsol", "isim": "Görünmezlik", "kod": "invisible"},
        {"kategori": "Konsol", "isim": "Açlık/Susuzluk Kapat", "kod": "nosurvival"},
    ],
    "the-forest": [
        {"kategori": "İnşaat", "isim": "Eşya Ver", "kod": "additem"},
        {"kategori": "Oyun", "isim": "Düşmanları Kapat", "kod": "enemies off"},
    ],
    "valheim": [
        {"kategori": "Konsol", "isim": "Ölümsüzlük", "kod": "god"},
        {"kategori": "Konsol", "isim": "Eşya Kopyala", "kod": "spawn Wood 50"},
    ],
    "terraria-tmod": [
        {"kategori": "Konsol", "isim": "Açlık Doldur", "kod": "c_sethealth(200)"},
        {"kategori": "Konsol", "isim": "Gece/Gündüz", "kod": "TheWinterStarts()"},
    ],
    "dont-starve": [
        {"kategori": "İpucu", "isim": "Akıl Sağlığı", "kod": "Garland / Şapka"},
        {"kategori": "İpucu", "isim": "Üs Savunması", "kod": "Tooth Traps"},
    ],
    "project-zomboid": [
        {"kategori": "İpucu", "isim": "Araç Bakımı", "kod": "Mekanik + Tamir"},
        {"kategori": "İpucu", "isim": "Yara Tedavisi", "kod": "Bandaj & Sterilizasyon"},
    ],
    "state-of-decay-2": [
        {"kategori": "İpucu", "isim": "Ruh Halini Koru", "kod": "Lounge & Kütüphane"},
        {"kategori": "İpucu", "isim": "Silah Tamiri", "kod": "Workshop"},
    ],
    "dying-light": [
        {"kategori": "İpucu", "isim": "Silah Tamiri", "kod": "Escort / Blueprint"},
        {"kategori": "İpucu", "isim": "Grappling Hook", "kod": "Survivor Seviyesi"},
    ],
    "control": [
        {"kategori": "İpucu", "isim": "Seize Gücü", "kod": "Düşman Dönüştürme"},
        {"kategori": "İpucu", "isim": "Mod Birleştirme", "kod": "Astral Construct"},
    ],
    "alan-wake-2": [
        {"kategori": "İpucu", "isim": "Case Board", "kod": "İpucu Eşleştirme"},
        {"kategori": "İpucu", "isim": "El Feneri Odağı", "kod": "Zayıf Nokta"},
    ],
    "resident-evil-4-remake": [
        {"kategori": "İpucu", "isim": "Bıçak Dayanıklılığı", "kod": "Tüccar Yükseltmesi"},
        {"kategori": "İpucu", "isim": "Hazine Kombo", "kod": "Mücevher Yerleştirme"},
    ],
    "metal-gear-solid-v": [
        {"kategori": "İpucu", "isim": "Fulton Çıkarma", "kod": "Yüksek Seviye Asker"},
        {"kategori": "İpucu", "isim": "Gece Operasyonu", "kod": "NVG & Quiet"},
    ],
    "xcom-2": [
        {"kategori": "Konsol", "isim": "Tur Bitir", "kod": "EndTurn"},
        {"kategori": "Konsol", "isim": "Kaynak Ekle", "kod": "GiveResource Supplies 500"},
    ],
    "crusader-kings-3": [
        {"kategori": "Konsol", "isim": "Dindarlık Ekle", "kod": "piety 2000"},
        {"kategori": "Konsol", "isim": "Korku Sıfırla", "kod": "dread 0"},
    ],
    "europa-universalis-4": [
        {"kategori": "Konsol", "isim": "Diplomatik Puan", "kod": "dip 500"},
        {"kategori": "Konsol", "isim": "İstikrar", "kod": "stability 3"},
    ],
    "hearts-of-iron-4": [
        {"kategori": "Konsol", "isim": "Araştırma", "kod": "research_on_icon_click"},
        {"kategori": "Konsol", "isim": "Manpower", "kod": "manpower 100000"},
    ],
    "stellaris": [
        {"kategori": "Konsol", "isim": "Etki Puanı", "kod": "influence 1000"},
        {"kategori": "Konsol", "isim": "Gemi Hızı", "kod": "instant_build"},
    ],
    "football-manager-24": [
        {"kategori": "İpucu", "isim": "Antrenman", "kod": "Maç Hazırlık Odaklı"},
        {"kategori": "İpucu", "isim": "Serbest Transfer", "kod": "Sözleşmesi Bitenler"},
    ],
    "fifa-career": [
        {"kategori": "İpucu", "isim": "Antrenman Planı", "kod": "Keskinlik & Kondisyon"},
        {"kategori": "İpucu", "isim": "Kiralık Opsiyon", "kod": "Satın Alma Maddesi"},
    ],
    "pes-6": [
        {"kategori": "İpucu", "isim": "Duran Top", "kod": "Falso & Güç Dengesi"},
        {"kategori": "İpucu", "isim": "Kondisyon", "kod": "Rotasyon"},
    ],
    "rocket-league": [
        {"kategori": "İpucu", "isim": "Boost Kontrolü", "kod": "Küçük Pad Rotası"},
        {"kategori": "İpucu", "isim": "Hız Flip", "kod": "Diagonal Flip"},
    ],
    "trackmania": [
        {"kategori": "İpucu", "isim": "Viraj Çizgisi", "kod": "İç Apeks"},
        {"kategori": "İpucu", "isim": "Hız Kaybı", "kod": "Temiz İniş"},
    ],
    "euro-truck-simulator-2": [
        {"kategori": "İpucu", "isim": "Hızlı Sefer", "kod": "Garaj Transferi"},
        {"kategori": "İpucu", "isim": "Yakıt Tasarrufu", "kod": "Cruise Control"},
    ],
    "american-truck-simulator": [
        {"kategori": "İpucu", "isim": "Garaj Geliri", "kod": "Çoklu Şoför"},
        {"kategori": "İpucu", "isim": "Ağır Yük", "kod": "Düşük Vites Torku"},
    ],
    "farming-simulator-22": [
        {"kategori": "İpucu", "isim": "İşçi Maliyeti", "kod": "Otomatik Tarla"},
        {"kategori": "İpucu", "isim": "Fiyat Takibi", "kod": "Yüksek Talep Ayı"},
    ],
    "sims-1": [
        {"kategori": "Oyun", "isim": "Hile Konsolu", "kod": "Ctrl + Shift + C"},
        {"kategori": "İpucu", "isim": "İlişki", "kod": "Sohbet & Hediye"},
    ],
    "rollercoaster-tycoon-2": [
        {"kategori": "İpucu", "isim": "Kuyruk Süresi", "kod": "Çıkış/Giriş Mesafesi"},
        {"kategori": "İpucu", "isim": "Bakım", "kod": "Tamirci Bölgeleri"},
    ],
    "zoo-tycoon-2": [
        {"kategori": "İpucu", "isim": "Alan İhtiyacı", "kod": "Biyom Genişliği"},
        {"kategori": "İpucu", "isim": "Bakıcı", "kod": "Temizlik & Besleme"},
    ],
    "stronghold-crusader": [
        {"kategori": "İpucu", "isim": "Vergi", "kod": "Yüksek Halk Desteği"},
        {"kategori": "İpucu", "isim": "Cephane", "kod": "Fletcher Kulesi"},
    ],
    "command-and-conquer-generals": [
        {"kategori": "İpucu", "isim": "Süper Silah", "kod": "Savunma Kalkanı"},
        {"kategori": "İpucu", "isim": "Hızlı Üretim", "kod": "Ek Bina"},
    ],
    "heroes-of-might-and-magic-3": [
        {"kategori": "Oyun", "isim": "Kutu Harita", "kod": "nwcgeneral"},
        {"kategori": "Birim", "isim": "Melekler", "kod": "nwctrojan"},
    ],
    "diablo-2": [
        {"kategori": "İpucu", "isim": "Dirence Karşı", "kod": "Resist Kalkan & Yüzük"},
        {"kategori": "İpucu", "isim": "Hızlı Geçiş", "kod": "Waypoint"},
    ],
    "baldurs-gate-3": [
        {"kategori": "İpucu", "isim": "Avantaj", "kod": "Yüksek Zemin & Gizlilik"},
        {"kategori": "İpucu", "isim": "Ticaret", "kod": "Onay Puanı"},
    ],
}

for slug, yeni_kodlar in TUM_OYUNLAR_FAZLA_KODLAR.items():
    if slug in HILELER and "PC" in HILELER[slug]["platformlar"]:
        HILELER[slug]["platformlar"]["PC"].extend(yeni_kodlar)
TUM_OYUNLAR_MEGA_KODLAR = {
    "gta-5": [
        {"kategori": "Araç", "isim": "Duster Uçak", "kod": "FLYSPRAY"},
        {"kategori": "Araç", "isim": "Rapid GT Spor", "kod": "RAPIDGT"},
        {"kategori": "Araç", "isim": "Trashmaster Kamyon", "kod": "TRASHED"},
        {"kategori": "Oyun", "isim": "Sarhoş Modu", "kod": "LIQUOR"},
    ],
    "rdr-2": [
        {"kategori": "At", "isim": "At Bağlantısını Artır", "kod": "A simple life, a lost art"},
        {"kategori": "İpucu", "isim": "Altın Külçe", "kod": "Limpany / Tren Soygunları"},
        {"kategori": "İpucu", "isim": "Efsanevi Hayvanlar", "kod": "Master Hunter"},
    ],
    "gta-san-andreas": [
        {"kategori": "Karakter", "isim": "Maksimum Stamina", "kod": "VKYPQCF"},
        {"kategori": "Karakter", "isim": "Maksimum Sürüş", "kod": "NATURALTALENT"},
        {"kategori": "Aranma", "isim": "2 Yıldız Ekle", "kod": "OSRBLHH"},
        {"kategori": "Oyun", "isim": "Trafik Agresif", "kod": "YLTEICZ"},
    ],
    "gta-vice-city": [
        {"kategori": "Araç", "isim": "Bloodring Banger", "kod": "TRAVELINSTYLE"},
        {"kategori": "Araç", "isim": "Sabre Turbo", "kod": "GETTHEREFAST"},
        {"kategori": "Oyun", "isim": "Kadınlar Silahlı", "kod": "CHICKSWITHGUNS"},
    ],
    "gta-iv": [
        {"kategori": "Araç", "isim": "SuperGT", "kod": "227-555-0168"},
        {"kategori": "Araç", "isim": "Turismo", "kod": "227-555-0147"},
        {"kategori": "Araç", "isim": "Police Cruiser", "kod": "911-555-0100"},
    ],
    "the-sims-4": [
        {"kategori": "Kariyer", "isim": "Okul Notunu Yükselt", "kod": "careers.promote Gradeschool"},
        {"kategori": "İlişki", "isim": "Dostluk Doldur", "kod": "modifyrelationship"},
        {"kategori": "Dünya", "isim": "Gizli Alan", "kod": "Sylvan Glade"},
    ],
    "age-of-empires-1": [
        {"kategori": "Kaynak", "isim": "1000 Taş", "kod": "QUARRY"},
        {"kategori": "Kaynak", "isim": "1000 Odun", "kod": "WOODSTOCK"},
        {"kategori": "Oyun", "isim": "Savaş Sisi", "kod": "REVEAL MAP"},
    ],
    "gta-3": [
        {"kategori": "Araç", "isim": "Dodo Uçak", "kod": "CHITTYCHITTYBB"},
        {"kategori": "Oyun", "isim": "Agresif Sürücüler", "kod": "ITSALLGOINGMAAD"},
        {"kategori": "Hava", "isim": "Yağmurlu Hava", "kod": "ILIKESCOTLAND"},
    ],
    "rdr-1": [
        {"kategori": "İpucu", "isim": "Kıyafet Setleri", "kod": "Scrap Toplama"},
        {"kategori": "İpucu", "isim": "Hızlı Seyahat", "kod": "Kamp Ateşi"},
    ],
    "bully": [
        {"kategori": "İpucu", "isim": "Serseri Saygınlığı", "kod": "Görev & Çete"},
        {"kategori": "İpucu", "isim": "Silah Dolabı", "kod": "Yurt Odası"},
    ],
    "age-of-empires-2": [
        {"kategori": "Kaynak", "isim": "1000 Taş", "kod": "ROCK ON"},
        {"kategori": "Birim", "isim": "Büyük Roket", "kod": "I LOVE THE MONKEY HEAD"},
        {"kategori": "Oyun", "isim": "Anında Yenilgi", "kod": "RESIGN"},
    ],
    "age-of-mythology": [
        {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "JUNK FOOD NIGHT"},
        {"kategori": "Birim", "isim": "Uçan Domuz", "kod": "SET ASCENDED"},
    ],
    "minecraft": [
        {"kategori": "Eşya", "isim": "Komut Bloğu", "kod": "/give @p command_block"},
        {"kategori": "Dünya", "isim": "Köy Bul", "kod": "/locate structure village"},
        {"kategori": "Zaman", "isim": "Gece Yarısı", "kod": "/time set midnight"},
    ],
    "skyrim": [
        {"kategori": "Eşya", "isim": "Daedric Zırh", "kod": "player.additem 0001396b 1"},
        {"kategori": "Yetenek", "isim": "Perk Puanı", "kod": "player.addperk"},
        {"kategori": "Hareket", "isim": "Hız Çarpanı", "kod": "player.setav speedmult 200"},
    ],
    "fallout-4": [
        {"kategori": "Eşya", "isim": "Fusion Core", "kod": "player.additem 00075fe4 10"},
        {"kategori": "İnşaat", "isim": "Sınır Kaldır", "kod": "Build Limit Mod"},
    ],
    "fallout-new-vegas": [
        {"kategori": "Eşya", "isim": "Stimpack", "kod": "player.additem 00015169 30"},
        {"kategori": "Hareket", "isim": "Hızlı Koşu", "kod": "player.setav speedmult 160"},
    ],
    "witcher-3": [
        {"kategori": "Eşya", "isim": "Aerondight", "kod": "additem('Aerondight')"},
        {"kategori": "İpucu", "isim": "Yağ & İksir", "kod": "Bestiary Zayıflıkları"},
    ],
    "the-sims-3": [
        {"kategori": "İnşaat", "isim": "Arsa Aç", "kod": "enablelotlocking true"},
        {"kategori": "İpucu", "isim": "Ödül Puanı", "kod": "Lifetime Happiness"},
    ],
    "warcraft-3": [
        {"kategori": "Oyun", "isim": "Anında İnşaat", "kod": "warp ten"},
        {"kategori": "Oyun", "isim": "Yiyecek Sınırı", "kod": "pointbreak"},
    ],
    "starcraft": [
        {"kategori": "Oyun", "isim": "Teknoloji", "kod": "medieval man"},
        {"kategori": "Oyun", "isim": "Yenilgi", "kod": "game over man"},
    ],
    "starcraft-2": [
        {"kategori": "İpucu", "isim": "Replay Analizi", "kod": "APM & Build Order"},
        {"kategori": "İpucu", "isim": "Kısayol", "kod": "Grid Layout"},
    ],
    "age-of-empires-3": [
        {"kategori": "Kaynak", "isim": "10.000 XP", "kod": "A recent study indicated that 100% of"},
        {"kategori": "İpucu", "isim": "Home City", "kod": "Kart Destesi"},
    ],
    "empire-earth": [
        {"kategori": "İpucu", "isim": "Çağ Atlama", "kod": "Capitol & Tech"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Wall & Tower"},
    ],
    "civilization-6": [
        {"kategori": "İpucu", "isim": "Turizm", "kod": "Eser & Milli Park"},
        {"kategori": "İpucu", "isim": "Üretim", "kod": "Sanayi Bölgesi"},
    ],
    "cities-skylines": [
        {"kategori": "İpucu", "isim": "Kirlilik", "kod": "Rüzgar Yönü"},
        {"kategori": "İpucu", "isim": "Eğitim", "kod": "Kampüs & Kütüphane"},
    ],
    "sims-2": [
        {"kategori": "İnşaat", "isim": "Tavan Yüksekliği", "kod": "boolProp dormSpecificToolsDisabled false"},
        {"kategori": "İpucu", "isim": "Aspiration", "kod": "Platinum Mod"},
    ],
    "mafia-1": [
        {"kategori": "İpucu", "isim": "Yarış Bölümü", "kod": "Kısayol & Fren"},
        {"kategori": "İpucu", "isim": "Silah Kontrolü", "kod": "Siper & Yeniden Doldurma"},
    ],
    "mafia-2": [
        {"kategori": "İpucu", "isim": "Garaj Kopyalama", "kod": "Kapı Önü Park"},
        {"kategori": "İpucu", "isim": "Dergi Avı", "kod": "Bölüm Tekrarı"},
    ],
    "sleeping-dogs": [
        {"kategori": "İpucu", "isim": "Dövüş Okulu", "kod": "Jade Heykelleri"},
        {"kategori": "İpucu", "isim": "Araç Çalma", "kod": "Action Hijack"},
    ],
    "saints-row-4": [
        {"kategori": "Güç", "isim": "Telekinezi", "kod": "telekinesis"},
        {"kategori": "Oyun", "isim": "Polis Yok", "kod": "notoriety"},
    ],
    "just-cause-3": [
        {"kategori": "İpucu", "isim": "Kaos Puanı", "kod": "Yakıt Tankı & Trafo"},
        {"kategori": "İpucu", "isim": "Hava Desteği", "kod": "Rebel Drop Beacon"},
    ],
    "watch-dogs-2": [
        {"kategori": "İpucu", "isim": "Gizli Operasyon", "kod": "Jumper Bot"},
        {"kategori": "İpucu", "isim": "Para Kasası", "kod": "NetHack Görüşü"},
    ],
    "cyberpunk-2077": [
        {"kategori": "Konsol", "isim": "Hızlı Seyahat", "kod": "Harita Noktaları"},
        {"kategori": "İpucu", "isim": "Siber Donanım", "kod": "Ripperdoc Kapasitesi"},
    ],
    "oblivion": [
        {"kategori": "Eşya", "isim": "Maymuncuk", "kod": "player.additem 0000000a 50"},
        {"kategori": "İpucu", "isim": "Büyü Yapımı", "kod": "Arcane University"},
    ],
    "morrowind": [
        {"kategori": "Eşya", "isim": "Botlar", "kod": "Blinding Speed"},
        {"kategori": "İpucu", "isim": "Eğitmen", "kod": "Skill Trainer"},
    ],
    "dragon-age-inquisition": [
        {"kategori": "İpucu", "isim": "Ejderha Avı", "kod": "Ateş Direnci"},
        {"kategori": "İpucu", "isim": "Kilit Açma", "kod": "Rogue Deft Hands"},
    ],
    "mass-effect-2": [
        {"kategori": "İpucu", "isim": "Biyotik Kombo", "kod": "Warp + Throw"},
        {"kategori": "İpucu", "isim": "Zırh Delme", "kod": "Incinerate"},
    ],
    "doom-eternal": [
        {"kategori": "İpucu", "isim": "Hızlı Silah", "kod": "Quick Switch"},
        {"kategori": "İpucu", "isim": "Can Doldurma", "kod": "Glory Kill"},
    ],
    "half-life-2": [
        {"kategori": "Eşya", "isim": "Buggy", "kod": "chfname"},
        {"kategori": "Oyun", "isim": "AI Dondur", "kod": "ai_disable"},
    ],
    "half-life-1": [
        {"kategori": "Eşya", "isim": "Zırh", "kod": "/give item_battery"},
        {"kategori": "Oyun", "isim": "Harita", "kod": "/map c1a0"},
    ],
    "portal-2": [
        {"kategori": "Eşya", "isim": "Portal Silahı", "kod": "upgrade_portalgun"},
        {"kategori": "Oyun", "isim": "Ağır Çekim", "kod": "host_timescale 0.5"},
    ],
    "counter-strike-16": [
        {"kategori": "Oyun", "isim": "İzleyici", "kod": "mp_fadetoblack 0"},
        {"kategori": "Oyun", "isim": "C4 Süresi", "kod": "mp_c4timer 35"},
    ],
    "terraria": [
        {"kategori": "İpucu", "isim": "Balıkçılık", "kod": "Crate Potion"},
        {"kategori": "İpucu", "isim": "Hızlı Ulaşım", "kod": "Pylon Ağı"},
    ],
    "stardew-valley": [
        {"kategori": "İpucu", "isim": "Seracılık", "kod": "Ancient Fruit"},
        {"kategori": "İpucu", "isim": "İnşaat", "kod": "Robin + Hardwood"},
    ],
    "factorio": [
        {"kategori": "Konsol", "isim": "Gece Görüşü", "kod": "/c game.player.insert{name=\"night-vision-equipment\", count=1}"},
        {"kategori": "Konsol", "isim": "Hız Sıfırla", "kod": "/c game.speed = 1"},
    ],
    "rimworld": [
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Killbox & Siper"},
        {"kategori": "İpucu", "isim": "Tıbbi Bakım", "kod": "Glitterworld Medicine"},
    ],
    "total-war-rome-2": [
        {"kategori": "İpucu", "isim": "Savaş Düzeni", "kod": "Testudo & Phalanx"},
        {"kategori": "İpucu", "isim": "Ajan Kullanımı", "kod": "Spy & Champion"},
    ],
    "mount-and-blade-warband": [
        {"kategori": "Birlik", "isim": "Birlik Yükselt", "kod": "Ctrl + X (Parti Ekranı)"},
        {"kategori": "İpucu", "isim": "Turnuva", "kod": "Bahis & Şehir"},
    ],
    "mount-and-blade-2": [
        {"kategori": "Konsol", "isim": "Yemek Ekle", "kod": "campaign.give_item grain 50"},
        {"kategori": "Konsol", "isim": "Odun Ekle", "kod": "campaign.give_item hardwood 50"},
    ],
    "need-for-speed-most-wanted": [
        {"kategori": "İpucu", "isim": "Junkman Parça", "kod": "Kara Liste Yarışları"},
        {"kategori": "İpucu", "isim": "Speedtrap", "kod": "Yüksek Hız Geçişi"},
    ],
    "need-for-speed-underground-2": [
        {"kategori": "İpucu", "isim": "GPS Kısayol", "kod": "Harita Kısayolları"},
        {"kategori": "İpucu", "isim": "URL Yarışları", "kod": "Lastik Isıtma"},
    ],
    "need-for-speed-carbon": [
        {"kategori": "İpucu", "isim": "Kanyon Skoru", "kod": "Yakın Takip"},
        {"kategori": "İpucu", "isim": "Araba Kilitleri", "kod": "Bölge Ele Geçirme"},
    ],
    "far-cry-3": [
        {"kategori": "İpucu", "isim": "Karakol", "kod": "Alarm Devre Dışı"},
        {"kategori": "İpucu", "isim": "Poker", "kod": "Masa Kazancı"},
    ],
    "far-cry-5": [
        {"kategori": "İpucu", "isim": "Hava Desteği", "kod": "Nick Rye"},
        {"kategori": "İpucu", "isim": "Av Köpeği", "kod": "Boomer İşaretleme"},
    ],
    "assassins-creed-2": [
        {"kategori": "İpucu", "isim": "Glif Bulmacaları", "kod": "Truth Videosu"},
        {"kategori": "İpucu", "isim": "Suikast Kuleleri", "kod": "Viewpoint"},
    ],
    "assassins-creed-brotherhood": [
        {"kategori": "İpucu", "isim": "Lonca Eğitimi", "kod": "10. Seviye Suikastçı"},
        {"kategori": "İpucu", "isim": "Gizli Görev", "kod": "Followers of Romulus"},
    ],
    "batman-arkham-city": [
        {"kategori": "İpucu", "isim": "Serbest Akış", "kod": "Cape Stun + Evade"},
        {"kategori": "İpucu", "isim": "Yan Görev", "kod": "Identity Thief"},
    ],
    "borderlands-2": [
        {"kategori": "İpucu", "isim": "Slag Silah", "kod": "Hasar Çarpanı"},
        {"kategori": "İpucu", "isim": "Sandık", "kod": "Shift Kodları"},
    ],
    "bioshock-infinite": [
        {"kategori": "İpucu", "isim": "Para Toplama", "kod": "Kasa & Kutu"},
        {"kategori": "İpucu", "isim": "Sky-Line", "kod": "Hızlı Yer Değiştirme"},
    ],
    "dishonored": [
        {"kategori": "İpucu", "isim": "Gizlilik", "kod": "Bend Time"},
        {"kategori": "İpucu", "isim": "Anahtar", "kod": "Pickpocket"},
    ],
    "deus-ex-human-revolution": [
        {"kategori": "İpucu", "isim": "Takdown", "kod": "Enerji Dengesi"},
        {"kategori": "İpucu", "isim": "Şifre", "kod": "Pocket Secretary"},
    ],
    "max-payne-2": [
        {"kategori": "Oyun", "isim": "New York Minute", "kod": "Ekstra Mod"},
        {"kategori": "İpucu", "isim": "Siper", "kod": "Shootdodge"},
    ],
    "max-payne-3": [
        {"kategori": "İpucu", "isim": "Last Stand", "kod": "Painkiller"},
        {"kategori": "İpucu", "isim": "Cephaneyi Koru", "kod": "Kafa Vuruşu"},
    ],
    "hitman-blood-money": [
        {"kategori": "İpucu", "isim": "Kılık Değiştirme", "kod": "Enforcer Alanı"},
        {"kategori": "İpucu", "isim": "Kaza", "kod": "Zehir & Halat"},
    ],
    "left-4-dead-2": [
        {"kategori": "Konsol", "isim": "Hızlı Yeniden Doğ", "kod": "respawn"},
        {"kategori": "Konsol", "isim": "Cadı Çağır", "kod": "z_spawn witch"},
    ],
    "team-fortress-2": [
        {"kategori": "Konsol", "isim": "Ölümsüzlük", "kod": "buddha"},
        {"kategori": "Konsol", "isim": "Harita Değiştir", "kod": "map cp_dustbowl"},
    ],
    "garrys-mod": [
        {"kategori": "Konsol", "isim": "Tüm Araçlar", "kod": "impulse 101"},
        {"kategori": "Konsol", "isim": "Yerçekimi", "kod": "sv_gravity 200"},
    ],
    "subnautica": [
        {"kategori": "Konsol", "isim": "Gece Yap", "kod": "night"},
        {"kategori": "Konsol", "isim": "Hızlı Kuluçka", "kod": "fasthatch"},
    ],
    "the-forest": [
        {"kategori": "İnşaat", "isim": "Sınırsız Log", "kod": "idealbuilding on"},
        {"kategori": "Oyun", "isim": "Hızlı Koşu", "kod": "speedrun on"},
    ],
    "valheim": [
        {"kategori": "Konsol", "isim": "Hava Kapat", "kod": "freefly"},
        {"kategori": "Konsol", "isim": "Tamir", "kod": "repair"},
    ],
    "terraria-tmod": [
        {"kategori": "Konsol", "isim": "Açlık Sıfırla", "kod": "c_sethealth(150)"},
        {"kategori": "Konsol", "isim": "Işınlan", "kod": "c_gonextstage()"},
    ],
    "dont-starve": [
        {"kategori": "İpucu", "isim": "Yaz Hazırlığı", "kod": "Endothermic Fire"},
        {"kategori": "İpucu", "isim": "Keşif", "kod": "Walking Cane"},
    ],
    "project-zomboid": [
        {"kategori": "İpucu", "isim": "Yiyecek Saklama", "kod": "Buzdolabı & Konserve"},
        {"kategori": "İpucu", "isim": "Ses Kontrolü", "kod": "Sessiz Hareket"},
    ],
    "state-of-decay-2": [
        {"kategori": "İpucu", "isim": "Veba Tedavisi", "kod": "Infirmary"},
        {"kategori": "İpucu", "isim": "Araç Yakıtı", "kod": "Rucksack"},
    ],
    "dying-light": [
        {"kategori": "İpucu", "isim": "UV Fener", "kod": "Volatile Kontrolü"},
        {"kategori": "İpucu", "isim": "Airdrop", "kod": "Gece Sonu Teslim"},
    ],
    "control": [
        {"kategori": "İpucu", "isim": "Kalkan", "kod": "Shield Rush"},
        {"kategori": "İpucu", "isim": "Yükseltme", "kod": "Uncorrupted Mod"},
    ],
    "alan-wake-2": [
        {"kategori": "İpucu", "isim": "Kaynak", "kod": "Kırılabilir Kutular"},
        {"kategori": "İpucu", "isim": "Harita", "kod": "Stashes"},
    ],
    "resident-evil-4-remake": [
        {"kategori": "İpucu", "isim": "Silah Çantası", "kod": "Charm Bonusları"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Parry Zamanlaması"},
    ],
    "metal-gear-solid-v": [
        {"kategori": "İpucu", "isim": "Personel", "kod": "S-Rank Direktör"},
        {"kategori": "İpucu", "isim": "Gizlilik", "kod": "Smoke Grenade"},
    ],
    "xcom-2": [
        {"kategori": "Konsol", "isim": "Görünmezlik", "kod": "ToggleUnlimitedActions"},
        {"kategori": "Konsol", "isim": "Hasar", "kod": "PowerUp"},
    ],
    "crusader-kings-3": [
        {"kategori": "Konsol", "isim": "Stres Sıfırla", "kod": "clear_traits"},
        {"kategori": "Konsol", "isim": "Altın", "kod": "gold 1000"},
    ],
    "europa-universalis-4": [
        {"kategori": "Konsol", "isim": "İnsan Gücü", "kod": "manpower 50"},
        {"kategori": "Konsol", "isim": "Kredi Kapat", "kod": "repay_loans"},
    ],
    "hearts-of-iron-4": [
        {"kategori": "Konsol", "isim": "Ekipman", "kod": "add_equipment 500"},
        {"kategori": "Konsol", "isim": "İstikrar", "kod": "stability 100"},
    ],
    "stellaris": [
        {"kategori": "Konsol", "isim": "Alaşım", "kod": "alloys 10000"},
        {"kategori": "Konsol", "isim": "Nüfus", "kod": "add_pop"},
    ],
    "football-manager-24": [
        {"kategori": "İpucu", "isim": "Kiralık", "kod": "Maaş Katkısı"},
        {"kategori": "İpucu", "isim": "Taktik", "kod": "Set Piece"},
    ],
    "fifa-career": [
        {"kategori": "İpucu", "isim": "Dinamik Potansiyel", "kod": "Form & Dakika"},
        {"kategori": "İpucu", "isim": "Gençlik", "kod": "Yıldız Gözlemci"},
    ],
    "pes-6": [
        {"kategori": "İpucu", "isim": "Serbest Vuruş", "kod": "Düşük Baraj"},
        {"kategori": "İpucu", "isim": "Pres", "kod": "Takım Dizilişi"},
    ],
    "rocket-league": [
        {"kategori": "İpucu", "isim": "50/50", "kod": "Top Merkezleme"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Backboard"},
    ],
    "trackmania": [
        {"kategori": "İpucu", "isim": "Air Brake", "kod": "Havada Fren"},
        {"kategori": "İpucu", "isim": "Release", "kod": "Direksiyon Yumuşatma"},
    ],
    "euro-truck-simulator-2": [
        {"kategori": "İpucu", "isim": "Park", "kod": "Geri Manevra"},
        {"kategori": "İpucu", "isim": "Hasar", "kod": "Servis Planı"},
    ],
    "american-truck-simulator": [
        {"kategori": "İpucu", "isim": "Kantar", "kod": "PrePass"},
        {"kategori": "İpucu", "isim": "Rota", "kod": "Otoyol Bağlantısı"},
    ],
    "farming-simulator-22": [
        {"kategori": "İpucu", "isim": "Kireç & Gübre", "kod": "Verim Artışı"},
        {"kategori": "İpucu", "isim": "Depo", "kod": "Silaj Yönetimi"},
    ],
    "sims-1": [
        {"kategori": "İpucu", "isim": "Beceri", "kod": "Kitaplık & Ayna"},
        {"kategori": "İpucu", "isim": "Parti", "kod": "Müzik & Yemek"},
    ],
    "rollercoaster-tycoon-2": [
        {"kategori": "İpucu", "isim": "Heyecan", "kod": "Tren Uzunluğu"},
        {"kategori": "İpucu", "isim": "Bilet", "kod": "Giriş Ücreti"},
    ],
    "zoo-tycoon-2": [
        {"kategori": "İpucu", "isim": "Üreme", "kod": "Gizli Alan"},
        {"kategori": "İpucu", "isim": "Güvenlik", "kod": "Çit Dayanımı"},
    ],
    "stronghold-crusader": [
        {"kategori": "İpucu", "isim": "Kuşatma", "kod": "Trebuchet"},
        {"kategori": "İpucu", "isim": "Gelir", "kod": "Pazar & Vergi"},
    ],
    "command-and-conquer-generals": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Supply Drop"},
        {"kategori": "İpucu", "isim": "Keşif", "kod": "Drone & Spy"},
    ],
    "heroes-of-might-and-magic-3": [
        {"kategori": "Oyun", "isim": "Tüm Binalar", "kod": "nwccastle"},
        {"kategori": "İpucu", "isim": "Kahraman", "kod": "Logistics"},
    ],
    "diablo-2": [
        {"kategori": "İpucu", "isim": "Hız", "kod": "Teleport"},
        {"kategori": "İpucu", "isim": "Kasa", "kod": "Shared Stash"},
    ],
    "baldurs-gate-3": [
        {"kategori": "İpucu", "isim": "Kamp", "kod": "Long Rest"},
        {"kategori": "İpucu", "isim": "Diyalog", "kod": "Inspiration Yeniden Atma"},
    ],
}

for slug, yeni_kodlar in TUM_OYUNLAR_MEGA_KODLAR.items():
    if slug in HILELER and "PC" in HILELER[slug]["platformlar"]:
        HILELER[slug]["platformlar"]["PC"].extend(yeni_kodlar)
BENZERSIZ_EK_KODLAR = {
    "gta-5": [
        {"kategori": "Araç", "isim": "Sanchez Motor", "kod": "OFFROAD"},
        {"kategori": "Araç", "isim": "Stunt Uçağı", "kod": "BARNSTORM"},
        {"kategori": "Araç", "isim": "Duster Uçak", "kod": "FLYSPRAY"},
        {"kategori": "Araç", "isim": "Rapid GT Spor", "kod": "RAPIDGT"},
        {"kategori": "Araç", "isim": "Trashmaster Kamyon", "kod": "TRASHED"},
        {"kategori": "Araç", "isim": "PCJ-600 Motor", "kod": "ROCKET"},
        {"kategori": "Araç", "isim": "BMX Bisiklet", "kod": "BANDIT"},
        {"kategori": "Hava", "isim": "Hava Durumunu Değiştir", "kod": "MAKEITRAIN"},
        {"kategori": "Oyun", "isim": "Kaygan Araçlar", "kod": "SNOWDAY"},
        {"kategori": "Oyun", "isim": "Sarhoş Modu", "kod": "LIQUOR"},
        {"kategori": "Karakter", "isim": "Özel Yetenek Doldur", "kod": "POWERUP"},
        {"kategori": "Karakter", "isim": "Gökyüzünden Düşüş", "kod": "SKYFALL"},
    ],
    "rdr-2": [
        {"kategori": "Harita", "isim": "Tam Haritayı Aç", "kod": "You long for sight and see nothing"},
        {"kategori": "Kamp", "isim": "Kamp Malzemeleri", "kod": "The bounty of this world"},
        {"kategori": "Onur", "isim": "Onur Seviyesini Artır", "kod": "Virtue unearned is not virtue"},
        {"kategori": "Silah", "isim": "Cephane Doldur", "kod": "Abundance is the dullest desire"},
        {"kategori": "İpucu", "isim": "Altın Külçe", "kod": "Limpany / Tren Soygunları"},
        {"kategori": "İpucu", "isim": "Efsanevi Hayvanlar", "kod": "Master Hunter"},
    ],
    "gta-san-andreas": [
        {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "LXGIWYL"},
        {"kategori": "Silah", "isim": "Silah Paketi 2", "kod": "PROFESSIONALSKIT"},
        {"kategori": "Silah", "isim": "Silah Paketi 3", "kod": "UZUMYMW"},
        {"kategori": "Karakter", "isim": "Sınırsız Can", "kod": "BAGUVIX"},
        {"kategori": "Karakter", "isim": "Maksimum Stamina", "kod": "VKYPQCF"},
        {"kategori": "Karakter", "isim": "Maksimum Sürüş", "kod": "NATURALTALENT"},
        {"kategori": "Araç", "isim": "Jetpack", "kod": "ROCKETMAN"},
        {"kategori": "Araç", "isim": "Tank (Rhino)", "kod": "AIWPRTON"},
        {"kategori": "Araç", "isim": "Uçan Arabalar", "kod": "CHITTYCHITTYBANGBANG"},
        {"kategori": "Araç", "isim": "Hydra Savaş Uçağı", "kod": "JUMPJET"},
        {"kategori": "Aranma", "isim": "2 Yıldız Ekle", "kod": "OSRBLHH"},
        {"kategori": "Oyun", "isim": "Trafik Agresif", "kod": "YLTEICZ"},
    ],
    "gta-vice-city": [
        {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "THUGSTOOLS"},
        {"kategori": "Silah", "isim": "Silah Paketi 2", "kod": "PROFESSIONALTOOLS"},
        {"kategori": "Silah", "isim": "Silah Paketi 3", "kod": "NUTTERTOOLS"},
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "ASPIRINE"},
        {"kategori": "Zırh", "isim": "Zırh Doldur", "kod": "PRECIOUSPROTECTION"},
        {"kategori": "Araç", "isim": "Tank (Rhino)", "kod": "PANZER"},
        {"kategori": "Araç", "isim": "Bloodring Banger", "kod": "TRAVELINSTYLE"},
        {"kategori": "Araç", "isim": "Sabre Turbo", "kod": "GETTHEREFAST"},
        {"kategori": "Oyun", "isim": "Kadınlar Silahlı", "kod": "CHICKSWITHGUNS"},
    ],
    "gta-iv": [
        {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "486-555-0100"},
        {"kategori": "Karakter", "isim": "Can ve Zırh", "kod": "362-555-0100"},
        {"kategori": "Aranma", "isim": "Aranmayı Kaldır", "kod": "267-555-0100"},
        {"kategori": "Araç", "isim": "Annihilator Helikopter", "kod": "359-555-0100"},
        {"kategori": "Araç", "isim": "SuperGT", "kod": "227-555-0168"},
        {"kategori": "Araç", "isim": "Turismo", "kod": "227-555-0147"},
        {"kategori": "Araç", "isim": "Police Cruiser", "kod": "911-555-0100"},
    ],
    "the-sims-4": [
        {"kategori": "Para", "isim": "50.000 Simoleon", "kod": "motherlode"},
        {"kategori": "Para", "isim": "1.000 Simoleon", "kod": "kaching"},
        {"kategori": "Konsol", "isim": "Hileleri Aç", "kod": "testingcheats true"},
        {"kategori": "İhtiyaç", "isim": "İhtiyaçları Doldur (Shift)", "kod": "Make Happy"},
        {"kategori": "Kariyer", "isim": "Okul Notunu Yükselt", "kod": "careers.promote Gradeschool"},
        {"kategori": "İlişki", "isim": "Dostluk Doldur", "kod": "modifyrelationship"},
        {"kategori": "Dünya", "isim": "Gizli Alan", "kod": "Sylvan Glade"},
    ],
    "age-of-empires-1": [
        {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "COINAGE"},
        {"kategori": "Kaynak", "isim": "1000 Yiyecek", "kod": "PEPPERONI PIZZA"},
        {"kategori": "Kaynak", "isim": "1000 Taş", "kod": "QUARRY"},
        {"kategori": "Kaynak", "isim": "1000 Odun", "kod": "WOODSTOCK"},
        {"kategori": "Birim", "isim": "Araba (Hızlı)", "kod": "POW"},
        {"kategori": "Oyun", "isim": "Savaş Sisi", "kod": "REVEAL MAP"},
        {"kategori": "Oyun", "isim": "Anında Yenilgi", "kod": "RESIGN"},
    ],
    "age-of-empires-2": [
        {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "ROBIN HOOD"},
        {"kategori": "Kaynak", "isim": "1000 Yiyecek", "kod": "CHEESE STEAK JIMMY'S"},
        {"kategori": "Kaynak", "isim": "1000 Taş", "kod": "ROCK ON"},
        {"kategori": "Birim", "isim": "Kobra Araba", "kod": "HOW DO YOU TURN THIS ON"},
        {"kategori": "Birim", "isim": "Büyük Roket", "kod": "I LOVE THE MONKEY HEAD"},
        {"kategori": "Oyun", "isim": "Savaş Sisi Kapat", "kod": "MARCO"},
    ],
    "minecraft": [
        {"kategori": "Mod", "isim": "Yaratıcı Mod", "kod": "/gamemode creative"},
        {"kategori": "Mod", "isim": "Hayatta Kalma", "kod": "/gamemode survival"},
        {"kategori": "Zaman", "isim": "Gündüz Yap", "kod": "/time set day"},
        {"kategori": "Zaman", "isim": "Gece Yarısı", "kod": "/time set midnight"},
        {"kategori": "Hava", "isim": "Hava Açık", "kod": "/weather clear"},
        {"kategori": "Eşya", "isim": "Komut Bloğu", "kod": "/give @p command_block"},
        {"kategori": "Dünya", "isim": "Köy Bul", "kod": "/locate structure village"},
    ],
    "skyrim": [
        {"kategori": "Para", "isim": "Altın Ekle", "kod": "player.additem f 10000"},
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "player.modav health 1000"},
        {"kategori": "Eşya", "isim": "Ejderha Kemiği", "kod": "player.additem 0003ada4 10"},
        {"kategori": "Eşya", "isim": "Daedric Zırh", "kod": "player.additem 0001396b 1"},
        {"kategori": "Yetenek", "isim": "Perk Puanı", "kod": "player.addperk"},
        {"kategori": "Hareket", "isim": "Hız Çarpanı", "kod": "player.setav speedmult 200"},
    ],
    "witcher-3": [
        {"kategori": "Para", "isim": "Kron Ekle", "kod": "addmoney(10000)"},
        {"kategori": "Seviye", "isim": "Seviye Atla", "kod": "levelup"},
        {"kategori": "Eşya", "isim": "Tamir Kiti", "kod": "additem('Repairkit', 10)"},
        {"kategori": "Eşya", "isim": "Aerondight", "kod": "additem('Aerondight')"},
        {"kategori": "İpucu", "isim": "Yağ & İksir", "kod": "Bestiary Zayıflıkları"},
    ],
}

# 1) Mevcut tüm oyunlardaki tekrar eden kayıtları temizle
for oyun_veri in HILELER.values():
    platformlar = oyun_veri.get("platformlar", {})
    for plat, liste in platformlar.items():
        gorulen = set()
        temiz_liste = []
        for item in liste:
            anahtar = (item.get("kategori", ""), item.get("isim", ""), item.get("kod", ""))
            if anahtar not in gorulen:
                gorulen.add(anahtar)
                temiz_liste.append(item)
        platformlar[plat] = temiz_liste

# 2) Yeni benzersiz kodları sadece yoksa ekle
for slug, yeni_kodlar in BENZERSIZ_EK_KODLAR.items():
    if slug in HILELER and "PC" in HILELER[slug]["platformlar"]:
        mevcut = HILELER[slug]["platformlar"]["PC"]
        gorulen = {(x.get("kategori", ""), x.get("isim", ""), x.get("kod", "")) for x in mevcut}
        for item in yeni_kodlar:
            anahtar = (item.get("kategori", ""), item.get("isim", ""), item.get("kod", ""))
            if anahtar not in gorulen:
                mevcut.append(item)
                gorulen.add(anahtar)
YENI_KOD_PAKETI_3 = {
    "gta-5": [
        {"kategori": "Araç", "isim": "Duke O'Death Zırhlı Araç", "kod": "DEATHCAR"},
        {"kategori": "Araç", "isim": "Kraken Denizaltı", "kod": "BUBBLES"},
        {"kategori": "Oyun", "isim": "Patlayıcı Mermiler", "kod": "HIGHEX"},
        {"kategori": "Oyun", "isim": "Alevli Mermiler", "kod": "INCENDIARY"},
        {"kategori": "Oyun", "isim": "Ağır Çekim Modu", "kod": "SLOWMO"},
    ],
    "rdr-2": [
        {"kategori": "At", "isim": "Savaş Atı Çağır", "kod": "You are a beast built for war"},
        {"kategori": "At", "isim": "Sınırsız At Dayanıklılığı", "kod": "The best of us will always die"},
        {"kategori": "İpucu", "isim": "Hızlı Silah Temizliği", "kod": "Gun Oil + Kamp"},
    ],
    "gta-san-andreas": [
        {"kategori": "Araç", "isim": "Vortex Hovercraft", "kod": "KGGGDKP"},
        {"kategori": "Araç", "isim": "Monster Kamyon", "kod": "AGBDLCID"},
        {"kategori": "Oyun", "isim": "Adrenalin Modu", "kod": "MUNASEF"},
        {"kategori": "Oyun", "isim": "Süper Zıplama", "kod": "KANGAROO"},
    ],
    "gta-vice-city": [
        {"kategori": "Araç", "isim": "Love Fist Limuzin", "kod": "ROCKANDROLLCAR"},
        {"kategori": "Araç", "isim": "Trashmaster Çöp Kamyonu", "kod": "RUBBISHCAR"},
        {"kategori": "Oyun", "isim": "İntihar Kodu", "kod": "ICANGOTOHELL"},
    ],
    "gta-iv": [
        {"kategori": "Araç", "isim": "NRG-900 Motor", "kod": "625-555-0100"},
        {"kategori": "Araç", "isim": "Comet Spor", "kod": "227-555-0175"},
    ],
    "the-sims-4": [
        {"kategori": "İhtiyaç", "isim": "Çürümeyi / Yaşlanmayı Durdur", "kod": "sims.hard_reset"},
        {"kategori": "Beceri", "isim": "Beceri Seviyesi (Örnek)", "kod": "stats.set_skill_level Major_Guitar 10"},
        {"kategori": "İnşaat", "isim": "Eşya Büyütme / Küçültme", "kod": "[ ve ] Tuşları"},
    ],
    "age-of-empires-1": [
        {"kategori": "Birim", "isim": "Hızlı Köylü / Kalkan", "kod": "HOYOHOYO"},
        {"kategori": "Oyun", "isim": "Anında Kazan", "kod": "HOME RUN"},
    ],
    "age-of-empires-2": [
        {"kategori": "Birim", "isim": "Uçan Köpek Balığı", "kod": "FURIOUS THE MONKEY BOY"},
        {"kategori": "Oyun", "isim": "Hızlı Teknoloji", "kod": "AEGIS"},
    ],
    "minecraft": [
        {"kategori": "Eşya", "isim": "Bariyer Bloğu", "kod": "/give @p barrier"},
        {"kategori": "Eşya", "isim": "Gece Görüşü İksiri", "kod": "/effect give @p night_vision 999 1 true"},
        {"kategori": "Dünya", "isim": "Çarpışma Hasarını Kapat", "kod": "/gamerule fallDamage false"},
    ],
    "skyrim": [
        {"kategori": "Eşya", "isim": "Sınırsız Taşıma Kapasitesi", "kod": "player.forceav carryweight 99999"},
        {"kategori": "Eşya", "isim": "Kilit Açma / Eşya Kopya", "kod": "unlock"},
        {"kategori": "Oyun", "isim": "Hava Durumu (Açık)", "kod": "fw 81a"},
    ],
    "fallout-4": [
        {"kategori": "Eşya", "isim": "Güç Zırhı Çerçevesi", "kod": "player.placeatme 0003e9e2"},
        {"kategori": "Oyun", "isim": "Hızlı Zaman", "kod": "set timescale to 1"},
    ],
    "fallout-new-vegas": [
        {"kategori": "Eşya", "isim": "Sunset Sarsaparilla Yıldızı", "kod": "player.additem 00103b1c 50"},
        {"kategori": "Oyun", "isim": "Karma Sıfırla", "kod": "setpqinstance"},
    ],
    "witcher-3": [
        {"kategori": "Eşya", "isim": "Zırh Tamir / İksir", "kod": "additem('Fisstech')"},
        {"kategori": "Oyun", "isim": "Güneş Doğumu", "kod": "settime(8)"},
    ],
    "cyberpunk-2077": [
        {"kategori": "Konsol", "isim": "Hızlı Sağlık", "kod": "Game.SetDebugFact(\"god_mode\", 1)"},
        {"kategori": "İpucu", "isim": "NCPD Tarayıcı", "kod": "Scanner + Quickhack"},
    ],
    "half-life-2": [
        {"kategori": "Eşya", "isim": "Airboat", "kod": "chfname"},
        {"kategori": "Oyun", "isim": "Sınırsız Koşu", "kod": "sv_unlimited_flight 1"},
    ],
    "counter-strike-16": [
        {"kategori": "Oyun", "isim": "Donma Süresi", "kod": "mp_freezetime 0"},
        {"kategori": "Oyun", "isim": "Dost Ateşi", "kod": "mp_friendlyfire 0"},
    ],
    "mount-and-blade-warband": [
        {"kategori": "Harita", "isim": "Tüm Haritayı Gör", "kod": "Ctrl + T (Hile Açık)"},
        {"kategori": "İpucu", "isim": "Köy Yağması", "kod": "Moral Dengesi"},
    ],
    "mount-and-blade-2": [
        {"kategori": "Konsol", "isim": "Odak Puanı", "kod": "campaign.add_focus_points_to_hero 5"},
        {"kategori": "Konsol", "isim": "Öznitelik Puanı", "kod": "campaign.add_attribute_points_to_hero 5"},
    ],
    "euro-truck-simulator-2": [
        {"kategori": "Konsol", "isim": "Zamanı Sabitle", "kod": "warp 0"},
        {"kategori": "İpucu", "isim": "Dorse Parkı", "kod": "Kamera 2 + F9"},
    ],
    "factorio": [
        {"kategori": "Konsol", "isim": "Harita Aydınlatma", "kod": "/c game.player.force.chart_all()"},
        {"kategori": "Konsol", "isim": "Zehir Temizle", "kod": "/c game.player.clear_items_inside_cursor()"},
    ],
    "valheim": [
        {"kategori": "Konsol", "isim": "Düşmanları Sil", "kod": "removedrops"},
        {"kategori": "Konsol", "isim": "Rüzgar Yönü", "kod": "wind 1 1"},
    ],
    "subnautica": [
        {"kategori": "Konsol", "isim": "Araç Tamir", "kod": "repair"},
        {"kategori": "Konsol", "isim": "Sis Kapat", "kod": "fog"},
    ],
    "the-forest": [
        {"kategori": "Oyun", "isim": "Hayvanları Kapat", "kod": "animals off"},
        {"kategori": "İnşaat", "isim": "Anında Bina", "kod": "instantbuild on"},
    ],
    "left-4-dead-2": [
        {"kategori": "Konsol", "isim": "Adrenalin Ver", "kod": "give adrenaline"},
        {"kategori": "Konsol", "isim": "Defibrilatör", "kod": "give defibrillator"},
    ],
    "team-fortress-2": [
        {"kategori": "Konsol", "isim": "Cephaneyi Sıfırla", "kod": "hurtme -999999"},
        {"kategori": "Konsol", "isim": "Süre Sınırı Yok", "kod": "mp_timelimit 0"},
    ],
    "garrys-mod": [
        {"kategori": "Konsol", "isim": "Tüm Varlıkları Sil", "kod": "g_ragdoll_maxcount 0"},
        {"kategori": "Konsol", "isim": "Yerçekimi Varsayılan", "kod": "sv_gravity 600"},
    ],
    "hearts-of-iron-4": [
        {"kategori": "Konsol", "isim": "Yakıt Ekle", "kod": "fuel 100000"},
        {"kategori": "Konsol", "isim": "Askeri Fabrika", "kod": "building_construction_speed"},
    ],
    "europa-universalis-4": [
        {"kategori": "Konsol", "isim": "Prestij", "kod": "prestige 100"},
        {"kategori": "Konsol", "isim": "Meşruiyet", "kod": "legitimacy 100"},
    ],
    "crusader-kings-3": [
        {"kategori": "Konsol", "isim": "Yaşlanmayı Durdur", "kod": " immortal"},
        {"kategori": "Konsol", "isim": "Rütbe Yükselt", "kod": "add_realm_law"},
    ],
    "stellaris": [
        {"kategori": "Konsol", "isim": "Araştırma Hızı", "kod": "instant_research"},
        {"kategori": "Konsol", "isim": "Kredi", "kod": "deposit"},
    ],
    "sims-1": [
        {"kategori": "İnşaat", "isim": "Kapı / Pencere Serbest", "kod": "autonomy 100"},
        {"kategori": "Oyun", "isim": "İsim Değiştir", "kod": "edit_char"},
    ],
    "heroes-of-might-and-magic-3": [
        {"kategori": "Oyun", "isim": "Harita Aç", "kod": "nwcavalanche"},
        {"kategori": "Birim", "isim": "Ejderhalar", "kod": "nwcconflux"},
    ],
}

for slug, yeni_kodlar in YENI_KOD_PAKETI_3.items():
    if slug in HILELER and "PC" in HILELER[slug]["platformlar"]:
        mevcut = HILELER[slug]["platformlar"]["PC"]
        gorulen = {(x.get("kategori", ""), x.get("isim", ""), x.get("kod", "")) for x in mevcut}
        for item in yeni_kodlar:
            anahtar = (item.get("kategori", ""), item.get("isim", ""), item.get("kod", ""))
            if anahtar not in gorulen:
                mevcut.append(item)
                gorulen.add(anahtar)
TUM_OYUNLAR_PS_KODLAR = {
    "gta-5": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük (5 Dakika)", "kod": "Sağ, X, Sağ, Sol, Sağ, R1, Sağ, Sol, X, Üçgen"},
        {"kategori": "Araç", "isim": "Buzzard Helikopter", "kod": "Daire, Daire, L1, Daire, Daire, Daire, L1, L2, R1, Üçgen, Daire, Üçgen"},
    ],
    "rdr-2": [
        {"kategori": "Karakter", "isim": "Can, Dayanıklılık ve Dead Eye", "kod": "You seek more than the world offers"},
        {"kategori": "Silah", "isim": "Silah Seti Ekle", "kod": "Greed is American Virtue"},
    ],
    "gta-san-andreas": [
        {"kategori": "Araç", "isim": "Jetpack", "kod": "L1, L2, R1, R2, Yukarı, Aşağı, Sol, Sağ, L1, L2, R1, R2, Yukarı, Aşağı, Sol, Sağ"},
        {"kategori": "Aranma", "isim": "Polis Peşine Düşmez", "kod": "Daire, Sağ, Daire, Sağ, Sol, Kare, X, Aşağı"},
    ],
    "gta-vice-city": [
        {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "R1, R2, L1, R2, Sol, Aşağı, Sağ, Yukarı, Sol, Aşağı, Sağ, Yukarı"},
        {"kategori": "Araç", "isim": "Arabalar Suda Gider", "kod": "Sağ, R2, Daire, R1, L2, Kare, R1, R2"},
    ],
    "gta-iv": [
        {"kategori": "Araç", "isim": "Annihilator Helikopter", "kod": "359-555-0100"},
        {"kategori": "Aranma", "isim": "Aranmayı Kaldır", "kod": "267-555-0100"},
    ],
    "the-sims-4": [
        {"kategori": "Konsol", "isim": "Hile Konsolu (PS)", "kod": "L1 + L2 + R1 + R2"},
        {"kategori": "Para", "isim": "50.000 Simoleon", "kod": "motherlode"},
    ],
    "age-of-empires-1": [
        {"kategori": "Platform", "isim": "Konsol Desteği", "kod": "PS Portu Yok - PC / İpucu"},
        {"kategori": "İpucu", "isim": "Hızlı Başlangıç", "kod": "Ekonomi & Savunma"},
    ],
    "gta-3": [
        {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "R2, R2, L1, R2, Sol, Aşağı, Sağ, Yukarı, Sol, Aşağı, Sağ, Yukarı"},
        {"kategori": "Araç", "isim": "Tank (Rhino)", "kod": "Daire, Daire, Daire, Daire, Daire, Daire, R1, L2, L1, Üçgen, Daire, Üçgen"},
    ],
    "rdr-1": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "THE ROOT OF ALL EVIL, WE THANK YOU!"},
        {"kategori": "At", "isim": "Yarış Atı Çağır", "kod": "NOW WHO PUT THAT THERE?"},
    ],
    "bully": [
        {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "L1 basılı tut -> Yukarı, Yukarı, Yukarı, Yukarı"},
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "L1 basılı tut -> R2, R2, R2"},
    ],
    "age-of-empires-2": [
        {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "ROBIN HOOD"},
        {"kategori": "İpucu", "isim": "Kontrolcü Ayarı", "kod": "Radial Menü Kısayolları"},
    ],
    "age-of-mythology": [
        {"kategori": "İpucu", "isim": "Tanrı Gücü", "kod": "Favor & Tapınak"},
        {"kategori": "İpucu", "isim": "Kontrolcü", "kod": "Otomatik Köylü"},
    ],
    "minecraft": [
        {"kategori": "Komut", "isim": "Yaratıcı Mod", "kod": "/gamemode creative"},
        {"kategori": "Kural", "isim": "Eşyalar Gitmesin", "kod": "/gamerule keepInventory true"},
    ],
    "skyrim": [
        {"kategori": "İpucu", "isim": "Eşya Çoğaltma", "kod": "Yoldaş + Drop Taktiği"},
        {"kategori": "Mod", "isim": "Konsol Modları", "kod": "Ana Menü -> Creations / Mods"},
    ],
    "fallout-4": [
        {"kategori": "Mod", "isim": "Mod Menüsü", "kod": "Ana Menü -> Mods"},
        {"kategori": "İpucu", "isim": "Yerleşim Limiti", "kod": "Silah Bırak & Depola"},
    ],
    "fallout-new-vegas": [
        {"kategori": "İpucu", "isim": "Hızlı Seviye", "kod": "Companion & Quest"},
        {"kategori": "İpucu", "isim": "Kasa", "kod": "Lucky 38 Süiti"},
    ],
    "witcher-3": [
        {"kategori": "İpucu", "isim": "Yağ & İksir", "kod": "Bestiary Zayıflıkları"},
        {"kategori": "İpucu", "isim": "Gwent", "kod": "Spy Kartları"},
    ],
    "the-sims-3": [
        {"kategori": "İpucu", "isim": "Yaşam Puanı", "kod": "Lifetime Wishes"},
        {"kategori": "İpucu", "isim": "İnşaat", "kod": "Serbest Yerleşim"},
    ],
    "warcraft-3": [
        {"kategori": "İpucu", "isim": "Mikro Kontrol", "kod": "Control Groups"},
        {"kategori": "İpucu", "isim": "Harita", "kod": "Keşif & Creep"},
    ],
    "starcraft": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "İşçi Üretimi"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Bunker & Cannon"},
    ],
    "starcraft-2": [
        {"kategori": "İpucu", "isim": "Build Order", "kod": "Erken Keşif"},
        {"kategori": "İpucu", "isim": "Co-op", "kod": "Mastery Puanları"},
    ],
    "age-of-empires-3": [
        {"kategori": "İpucu", "isim": "Home City", "kod": "Kart Destesi"},
        {"kategori": "İpucu", "isim": "Ticaret", "kod": "Trading Post"},
    ],
    "empire-earth": [
        {"kategori": "İpucu", "isim": "Çağ Atlama", "kod": "Capitol & Tech"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Wall & Tower"},
    ],
    "civilization-6": [
        {"kategori": "İpucu", "isim": "Turizm", "kod": "Eser & Milli Park"},
        {"kategori": "İpucu", "isim": "Üretim", "kod": "Sanayi Bölgesi"},
    ],
    "cities-skylines": [
        {"kategori": "İpucu", "isim": "Trafik Akışı", "kod": "Kavşak & Toplu Taşıma"},
        {"kategori": "İpucu", "isim": "Bütçe", "kod": "Vergi Dilimleri"},
    ],
    "sims-2": [
        {"kategori": "İpucu", "isim": "Aspiration", "kod": "Platinum Mod"},
        {"kategori": "İpucu", "isim": "Beceri", "kod": "Kitaplık & Ayna"},
    ],
    "mafia-1": [
        {"kategori": "İpucu", "isim": "Free Ride", "kod": "Serbest Mod Görevleri"},
        {"kategori": "İpucu", "isim": "Garaj", "kod": "Araç Koleksiyonu"},
    ],
    "mafia-2": [
        {"kategori": "İpucu", "isim": "Para Kasma", "kod": "Derek Araç Teslimatı"},
        {"kategori": "İpucu", "isim": "Garaj Kopyalama", "kod": "Kapı Önü Park"},
    ],
    "sleeping-dogs": [
        {"kategori": "İpucu", "isim": "Triad XP", "kod": "Çevresel Finisher"},
        {"kategori": "İpucu", "isim": "Altın Statü", "kod": "Jade Statues"},
    ],
    "saints-row-4": [
        {"kategori": "Güç", "isim": "Süper Hız", "kod": "vroom"},
        {"kategori": "Oyun", "isim": "Polis Yok", "kod": "notoriety"},
    ],
    "just-cause-3": [
        {"kategori": "İpucu", "isim": "Wingsuit", "kod": "Di Ravello Teypleri"},
        {"kategori": "İpucu", "isim": "Hava Desteği", "kod": "Rebel Drop"},
    ],
    "watch-dogs-2": [
        {"kategori": "İpucu", "isim": "Takipçi Kasma", "kod": "DedSec Etkinlikleri"},
        {"kategori": "İpucu", "isim": "Gizli Para", "kod": "Harita Çantaları"},
    ],
    "cyberpunk-2077": [
        {"kategori": "İpucu", "isim": "Hızlı Seyahat", "kod": "Data Term Terminaller"},
        {"kategori": "İpucu", "isim": "Siber Donanım", "kod": "Ripperdoc Kapasitesi"},
    ],
    "oblivion": [
        {"kategori": "İpucu", "isim": "Büyü Yapımı", "kod": "Arcane University"},
        {"kategori": "İpucu", "isim": "Hızlı Seviye", "kod": "Acrobatics & Athletics"},
    ],
    "morrowind": [
        {"kategori": "İpucu", "isim": "Eğitmen", "kod": "Skill Trainer"},
        {"kategori": "İpucu", "isim": "Keşif", "kod": "Silt Strider & Guild"},
    ],
    "dragon-age-inquisition": [
        {"kategori": "İpucu", "isim": "Malzeme", "kod": "Val Royeaux Satıcı"},
        {"kategori": "İpucu", "isim": "Etki Puanı", "kod": "War Table & Rifts"},
    ],
    "mass-effect-2": [
        {"kategori": "İpucu", "isim": "Sadakat", "kod": "Ekip Yükseltmeleri"},
        {"kategori": "İpucu", "isim": "Kaynak", "kod": "Zengin Gezegenler"},
    ],
    "doom-eternal": [
        {"kategori": "İpucu", "isim": "Sentinel Crystal", "kod": "Can / Zırh / Cephane"},
        {"kategori": "İpucu", "isim": "Slayer Gates", "kod": "Unmaykr Anahtarı"},
    ],
    "half-life-2": [
        {"kategori": "İpucu", "isim": "Gravity Gun", "kod": "Fizik Bulmacaları"},
        {"kategori": "İpucu", "isim": "Cephane", "kod": "Sandık & Taret"},
    ],
    "half-life-1": [
        {"kategori": "İpucu", "isim": "Siper", "kod": "Taret & Lazer"},
        {"kategori": "İpucu", "isim": "Can", "kod": "HEV Şarj İstasyonu"},
    ],
    "portal-2": [
        {"kategori": "İpucu", "isim": "Co-op", "kod": "Ping & İşaret Sistemi"},
        {"kategori": "İpucu", "isim": "Portal", "kod": "Momentum Geçişi"},
    ],
    "counter-strike-16": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Eco & Force Buy"},
        {"kategori": "İpucu", "isim": "Nişan", "kod": "Crosshair & Recoil"},
    ],
    "terraria": [
        {"kategori": "İpucu", "isim": "Hızlı Maden", "kod": "Mining Potion + Spelunker"},
        {"kategori": "İpucu", "isim": "Ulaşım", "kod": "Pylon Ağı"},
    ],
    "stardew-valley": [
        {"kategori": "İpucu", "isim": "Pasif Gelir", "kod": "Keg / Preserves Jar"},
        {"kategori": "İpucu", "isim": "Seracılık", "kod": "Ancient Fruit"},
    ],
    "factorio": [
        {"kategori": "İpucu", "isim": "Otomasyon", "kod": "Blueprint Kütüphanesi"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Laser Turret Hattı"},
    ],
    "rimworld": [
        {"kategori": "İpucu", "isim": "Koloni", "kod": "Depo & Atölye Yakınlığı"},
        {"kategori": "İpucu", "isim": "Moral", "kod": "Heykel & Güzel Oda"},
    ],
    "total-war-rome-2": [
        {"kategori": "İpucu", "isim": "Savaş Düzeni", "kod": "Testudo & Phalanx"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Ticaret Anlaşmaları"},
    ],
    "mount-and-blade-warband": [
        {"kategori": "İpucu", "isim": "Turnuva", "kod": "Bahis & Şehir"},
        {"kategori": "İpucu", "isim": "Birlik", "kod": "Yükseltme & Moral"},
    ],
    "mount-and-blade-2": [
        {"kategori": "İpucu", "isim": "Kervan & Atölye", "kod": "Şehir Gelir Dengesi"},
        {"kategori": "İpucu", "isim": "Turnuva", "kod": "Bahis & Şehir"},
    ],
    "need-for-speed-most-wanted": [
        {"kategori": "İpucu", "isim": "Bounty", "kod": "Milestone & Pursuit Breakers"},
        {"kategori": "İpucu", "isim": "Araç", "kod": "Kara Liste Yarışları"},
    ],
    "need-for-speed-underground-2": [
        {"kategori": "İpucu", "isim": "Dyno", "kod": "Turbo & Aktarım"},
        {"kategori": "İpucu", "isim": "Yıldız", "kod": "DVD Kapak Çekimleri"},
    ],
    "need-for-speed-carbon": [
        {"kategori": "İpucu", "isim": "Kanyon", "kod": "Drafting & Drift"},
        {"kategori": "İpucu", "isim": "Ekip", "kod": "Blocker / Scout"},
    ],
    "far-cry-3": [
        {"kategori": "İpucu", "isim": "Çanta", "kod": "Hayvan Derisi Avı"},
        {"kategori": "İpucu", "isim": "Karakol", "kod": "Alarm Devre Dışı"},
    ],
    "far-cry-5": [
        {"kategori": "İpucu", "isim": "Prepper Stashes", "kod": "Perk Dergileri"},
        {"kategori": "İpucu", "isim": "Uzmanlar", "kod": "Boomer & Grace"},
    ],
    "assassins-creed-2": [
        {"kategori": "İpucu", "isim": "Villa Geliri", "kod": "Monteriggioni Yenileme"},
        {"kategori": "İpucu", "isim": "Altair Zırhı", "kod": "6 Suikastçi Mührü"},
    ],
    "assassins-creed-brotherhood": [
        {"kategori": "İpucu", "isim": "Borgia Kuleleri", "kod": "Yakın Kule Yakma"},
        {"kategori": "İpucu", "isim": "Lonca", "kod": "Kontrat Görevleri"},
    ],
    "batman-arkham-city": [
        {"kategori": "Kostüm", "isim": "Kostüm Kilidi", "kod": "Sol, Sol, Aşağı, Aşağı, Sol, Sol, Yukarı, Yukarı, Yukarı, Aşağı"},
        {"kategori": "İpucu", "isim": "Riddler Trofileri", "kod": "Riddler Informants"},
    ],
    "borderlands-2": [
        {"kategori": "Ganimet", "isim": "Shift Kodları", "kod": "Extras -> Shift Code"},
        {"kategori": "İpucu", "isim": "Altın Anahtar", "kod": "Sanctuary Sandığı"},
    ],
    "bioshock-infinite": [
        {"kategori": "Mod", "isim": "1999 Modu", "kod": "Yukarı, Yukarı, Aşağı, Aşağı, Sol, Sağ, Sol, Sağ, Daire, X"},
        {"kategori": "İpucu", "isim": "Infusion", "kod": "Can / Kalkan / Salt"},
    ],
    "dishonored": [
        {"kategori": "İpucu", "isim": "Rune & Bonecharm", "kod": "Heart Takibi"},
        {"kategori": "İpucu", "isim": "Low Chaos", "kod": "Non-Lethal Taktik"},
    ],
    "deus-ex-human-revolution": [
        {"kategori": "İpucu", "isim": "Praxis Kit", "kod": "LIMB Klinikleri"},
        {"kategori": "İpucu", "isim": "Hack", "kod": "Nuke / Stop Worms"},
    ],
    "max-payne-2": [
        {"kategori": "İpucu", "isim": "Bullet Time", "kod": "Siper & Zamanlama"},
        {"kategori": "İpucu", "isim": "Mod", "kod": "Dead Man Walking"},
    ],
    "max-payne-3": [
        {"kategori": "İpucu", "isim": "Altın Silah", "kod": "Bölüm Taraması"},
        {"kategori": "İpucu", "isim": "Last Man Standing", "kod": "Painkiller Stoku"},
    ],
    "hitman-blood-money": [
        {"kategori": "İpucu", "isim": "Silent Assassin", "kod": "Kıyafet & Kaza"},
        {"kategori": "İpucu", "isim": "Rüşvet", "kod": "Notoriety Düşürme"},
    ],
    "left-4-dead-2": [
        {"kategori": "İpucu", "isim": "Takım", "kod": "Adrenalin & Defib"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Pipe Bomb & Bile"},
    ],
    "team-fortress-2": [
        {"kategori": "İpucu", "isim": "Sınıf", "kod": "Spy Check & Uber"},
        {"kategori": "İpucu", "isim": "Eğitim", "kod": "Offline Bot Lobby"},
    ],
    "garrys-mod": [
        {"kategori": "İpucu", "isim": "Araçlar", "kod": "Q Menüsü & Duplicator"},
        {"kategori": "İpucu", "isim": "Fizik", "kod": "Weld & Thruster"},
    ],
    "subnautica": [
        {"kategori": "İpucu", "isim": "Oksijen", "kod": "Brain Coral & Pipe"},
        {"kategori": "İpucu", "isim": "Araç", "kod": "Seamoth / Prawn Mod"},
    ],
    "the-forest": [
        {"kategori": "İpucu", "isim": "Üs", "kod": "Custom Building"},
        {"kategori": "İpucu", "isim": "Mağara", "kod": "Modern Axe & Rebreather"},
    ],
    "valheim": [
        {"kategori": "İpucu", "isim": "Portal", "kod": "Maden Dışı Hızlı Geçiş"},
        {"kategori": "İpucu", "isim": "Yemek", "kod": "3 Farklı Besin"},
    ],
    "terraria-tmod": [
        {"kategori": "İpucu", "isim": "Mod", "kod": "PC Odaklı - İpucu"},
        {"kategori": "İpucu", "isim": "Boss", "kod": "Arena Hazırlığı"},
    ],
    "dont-starve": [
        {"kategori": "İpucu", "isim": "Kış", "kod": "Thermal Stone"},
        {"kategori": "İpucu", "isim": "Akıl Sağlığı", "kod": "Garland & Şapka"},
    ],
    "project-zomboid": [
        {"kategori": "İpucu", "isim": "Sandbox", "kod": "Loot & XP Ayarları"},
        {"kategori": "İpucu", "isim": "Güvenlik", "kod": "Barikat & Sessizlik"},
    ],
    "state-of-decay-2": [
        {"kategori": "İpucu", "isim": "Influence", "kod": "Infestation Temizliği"},
        {"kategori": "İpucu", "isim": "Silah", "kod": "Workshop Tamir"},
    ],
    "dying-light": [
        {"kategori": "İpucu", "isim": "Legend", "kod": "DROPs Teslimatı"},
        {"kategori": "İpucu", "isim": "Hareket", "kod": "Grappling Hook"},
    ],
    "control": [
        {"kategori": "Genel", "isim": "Erişilebilirlik", "kod": "Options -> Gameplay -> Assists"},
        {"kategori": "İpucu", "isim": "Seize", "kod": "Düşman Dönüştürme"},
    ],
    "alan-wake-2": [
        {"kategori": "Genel", "isim": "Yardımcılar", "kod": "Options -> Gameplay"},
        {"kategori": "İpucu", "isim": "Lunchbox", "kod": "Manuscript Sayfaları"},
    ],
    "resident-evil-4-remake": [
        {"kategori": "Bonus", "isim": "Bonus Silahlar", "kod": "CP Mağazası"},
        {"kategori": "İpucu", "isim": "Bıçak", "kod": "Tüccar Yükseltmesi"},
    ],
    "metal-gear-solid-v": [
        {"kategori": "İpucu", "isim": "Fulton", "kod": "Yüksek Seviye Asker"},
        {"kategori": "İpucu", "isim": "S-Rank", "kod": "Gizlilik & Hız"},
    ],
    "xcom-2": [
        {"kategori": "İpucu", "isim": "Taktik", "kod": "Overwatch & Flank"},
        {"kategori": "İpucu", "isim": "Üs", "kod": "Engineer & Scientist"},
    ],
    "crusader-kings-3": [
        {"kategori": "İpucu", "isim": "Hanedan", "kod": "Evlilik & İttifak"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Stewardship"},
    ],
    "europa-universalis-4": [
        {"kategori": "İpucu", "isim": "Diplomasi", "kod": "AE Yönetimi"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Ticaret Merkezi"},
    ],
    "hearts-of-iron-4": [
        {"kategori": "İpucu", "isim": "Üretim", "kod": "Fabrika Verimliliği"},
        {"kategori": "İpucu", "isim": "Lojistik", "kod": "Tedarik Hatları"},
    ],
    "stellaris": [
        {"kategori": "İpucu", "isim": "Araştırma", "kod": "Survey & Anomaly"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "District Dengesi"},
    ],
    "football-manager-24": [
        {"kategori": "İpucu", "isim": "Transfer", "kod": "Wonderkids & Scouting"},
        {"kategori": "İpucu", "isim": "Antrenman", "kod": "Maç Hazırlığı"},
    ],
    "fifa-career": [
        {"kategori": "İpucu", "isim": "Akademi", "kod": "Scout Talimatları"},
        {"kategori": "İpucu", "isim": "Kondisyon", "kod": "Rotasyon"},
    ],
    "pes-6": [
        {"kategori": "İpucu", "isim": "Master League", "kod": "Genç Oyuncu"},
        {"kategori": "İpucu", "isim": "Duran Top", "kod": "Falso & Güç"},
    ],
    "rocket-league": [
        {"kategori": "Antrenman", "isim": "Serbest Mod", "kod": "Free Play"},
        {"kategori": "İpucu", "isim": "Boost", "kod": "Küçük Pad Rotası"},
    ],
    "trackmania": [
        {"kategori": "İpucu", "isim": "Viraj", "kod": "İç Apeks"},
        {"kategori": "İpucu", "isim": "Madalya", "kod": "Ghost Analizi"},
    ],
    "euro-truck-simulator-2": [
        {"kategori": "İpucu", "isim": "Gelir", "kod": "Garaj & Şoför"},
        {"kategori": "İpucu", "isim": "Sürüş", "kod": "Cruise Control"},
    ],
    "american-truck-simulator": [
        {"kategori": "İpucu", "isim": "Gelir", "kod": "Çoklu Şoför"},
        {"kategori": "İpucu", "isim": "Ağır Yük", "kod": "Düşük Vites"},
    ],
    "farming-simulator-22": [
        {"kategori": "İpucu", "isim": "Hasat", "kod": "Kontrat Görevleri"},
        {"kategori": "İpucu", "isim": "Fiyat", "kod": "Yüksek Talep Ayı"},
    ],
    "sims-1": [
        {"kategori": "İpucu", "isim": "İlişki", "kod": "Sohbet & Hediye"},
        {"kategori": "İpucu", "isim": "Beceri", "kod": "Kitaplık & Ayna"},
    ],
    "rollercoaster-tycoon-2": [
        {"kategori": "İpucu", "isim": "Park", "kod": "Temizlik & Eğlence"},
        {"kategori": "İpucu", "isim": "Kuyruk", "kod": "Çıkış/Giriş Mesafesi"},
    ],
    "zoo-tycoon-2": [
        {"kategori": "İpucu", "isim": "Habitat", "kod": "Biyom Uyumu"},
        {"kategori": "İpucu", "isim": "Ün", "kod": "5 Yıldız Park"},
    ],
    "stronghold-crusader": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Bira & Ekmek"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Hendek & Kule"},
    ],
    "command-and-conquer-generals": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Supply Center"},
        {"kategori": "İpucu", "isim": "Genel Puan", "kod": "Birim İmhası"},
    ],
    "heroes-of-might-and-magic-3": [
        {"kategori": "İpucu", "isim": "Kahraman", "kod": "Logistics & Pathfinding"},
        {"kategori": "İpucu", "isim": "Kale", "kod": "Erken Ekonomi"},
    ],
    "diablo-2": [
        {"kategori": "İpucu", "isim": "MF Kasma", "kod": "Boss Run"},
        {"kategori": "İpucu", "isim": "Rune", "kod": "Countess Koşusu"},
    ],
    "baldurs-gate-3": [
        {"kategori": "İpucu", "isim": "Kamp", "kod": "Long Rest"},
        {"kategori": "İpucu", "isim": "Diyalog", "kod": "Inspiration"},
    ],
}

for slug, oyun_veri in HILELER.items():
    platformlar = oyun_veri.setdefault("platformlar", {})
    mevcut = platformlar.setdefault("PlayStation", [])
    gorulen = {(x.get("kategori", ""), x.get("isim", ""), x.get("kod", "")) for x in mevcut}

    for item in TUM_OYUNLAR_PS_KODLAR.get(slug, []):
        anahtar = (item.get("kategori", ""), item.get("isim", ""), item.get("kod", ""))
        if anahtar not in gorulen:
            mevcut.append(item)
            gorulen.add(anahtar)
XBOX_TAM_KATALOG = {
    "gta-5": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük (5 Dakika)", "kod": "Sağ, A, Sağ, Sol, Sağ, RB, Sağ, Sol, A, Y"},
        {"kategori": "Araç", "isim": "Buzzard Helikopter", "kod": "B, B, LB, B, B, B, LB, LT, RB, Y, B, Y"},
    ],
    "rdr-2": [
        {"kategori": "Karakter", "isim": "Can, Dayanıklılık ve Dead Eye", "kod": "You seek more than the world offers"},
        {"kategori": "Silah", "isim": "Silah Seti Ekle", "kod": "Greed is American Virtue"},
    ],
    "gta-san-andreas": [
        {"kategori": "Araç", "isim": "Jetpack", "kod": "LB, LT, RB, RT, Yukarı, Aşağı, Sol, Sağ, LB, LT, RB, RT, Yukarı, Aşağı, Sol, Sağ"},
        {"kategori": "Aranma", "isim": "Polis Peşine Düşmez", "kod": "B, Sağ, B, Sağ, Sol, X, A, Aşağı"},
    ],
    "gta-vice-city": [
        {"kategori": "Silah", "isim": "Silah Paketi 1", "kod": "RB, RT, LB, RT, Sol, Aşağı, Sağ, Yukarı, Sol, Aşağı, Sağ, Yukarı"},
        {"kategori": "Araç", "isim": "Arabalar Suda Gider", "kod": "Sağ, RT, B, RB, LT, X, RB, RT"},
    ],
    "gta-iv": [
        {"kategori": "Araç", "isim": "Annihilator Helikopter", "kod": "359-555-0100"},
        {"kategori": "Aranma", "isim": "Aranmayı Kaldır", "kod": "267-555-0100"},
    ],
    "the-sims-4": [
        {"kategori": "Konsol", "isim": "Hile Konsolu (Xbox)", "kod": "LB + LT + RB + RT"},
        {"kategori": "Para", "isim": "50.000 Simoleon", "kod": "motherlode"},
    ],
    "age-of-empires-1": [
        {"kategori": "Platform", "isim": "Konsol Desteği", "kod": "Xbox Portu Yok - PC / İpucu"},
        {"kategori": "İpucu", "isim": "Hızlı Başlangıç", "kod": "Ekonomi & Savunma"},
    ],
    "gta-3": [
        {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "RT, RT, LB, RT, Sol, Aşağı, Sağ, Yukarı, Sol, Aşağı, Sağ, Yukarı"},
        {"kategori": "Araç", "isim": "Tank (Rhino)", "kod": "B, B, B, B, B, B, RB, LT, LB, Y, B, Y"},
    ],
    "rdr-1": [
        {"kategori": "Karakter", "isim": "Ölümsüzlük", "kod": "THE ROOT OF ALL EVIL, WE THANK YOU!"},
        {"kategori": "At", "isim": "Yarış Atı Çağır", "kod": "NOW WHO PUT THAT THERE?"},
    ],
    "bully": [
        {"kategori": "Silah", "isim": "Tüm Silahlar", "kod": "LB basılı tut -> Yukarı, Yukarı, Yukarı, Yukarı"},
        {"kategori": "Karakter", "isim": "Can Doldur", "kod": "LB basılı tut -> RT, RT, RT"},
    ],
    "age-of-empires-2": [
        {"kategori": "Kaynak", "isim": "1000 Altın", "kod": "ROBIN HOOD"},
        {"kategori": "İpucu", "isim": "Kontrolcü Ayarı", "kod": "Radial Menü Kısayolları"},
    ],
    "age-of-mythology": [
        {"kategori": "İpucu", "isim": "Tanrı Gücü", "kod": "Favor & Tapınak"},
        {"kategori": "İpucu", "isim": "Kontrolcü", "kod": "Otomatik Köylü"},
    ],
    "minecraft": [
        {"kategori": "Komut", "isim": "Yaratıcı Mod", "kod": "/gamemode creative"},
        {"kategori": "Kural", "isim": "Eşyalar Gitmesin", "kod": "/gamerule keepInventory true"},
    ],
    "skyrim": [
        {"kategori": "İpucu", "isim": "Eşya Çoğaltma", "kod": "Yoldaş + Drop Taktiği"},
        {"kategori": "Mod", "isim": "Konsol Modları", "kod": "Ana Menü -> Creations / Mods"},
    ],
    "fallout-4": [
        {"kategori": "Mod", "isim": "Mod Menüsü", "kod": "Ana Menü -> Mods"},
        {"kategori": "İpucu", "isim": "Yerleşim Limiti", "kod": "Silah Bırak & Depola"},
    ],
    "fallout-new-vegas": [
        {"kategori": "İpucu", "isim": "Hızlı Seviye", "kod": "Companion & Quest"},
        {"kategori": "İpucu", "isim": "Kasa", "kod": "Lucky 38 Süiti"},
    ],
    "witcher-3": [
        {"kategori": "İpucu", "isim": "Yağ & İksir", "kod": "Bestiary Zayıflıkları"},
        {"kategori": "İpucu", "isim": "Gwent", "kod": "Spy Kartları"},
    ],
    "the-sims-3": [
        {"kategori": "İpucu", "isim": "Yaşam Puanı", "kod": "Lifetime Wishes"},
        {"kategori": "İpucu", "isim": "İnşaat", "kod": "Serbest Yerleşim"},
    ],
    "warcraft-3": [
        {"kategori": "İpucu", "isim": "Mikro Kontrol", "kod": "Control Groups"},
        {"kategori": "İpucu", "isim": "Harita", "kod": "Keşif & Creep"},
    ],
    "starcraft": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "İşçi Üretimi"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Bunker & Cannon"},
    ],
    "starcraft-2": [
        {"kategori": "İpucu", "isim": "Build Order", "kod": "Erken Keşif"},
        {"kategori": "İpucu", "isim": "Co-op", "kod": "Mastery Puanları"},
    ],
    "age-of-empires-3": [
        {"kategori": "İpucu", "isim": "Home City", "kod": "Kart Destesi"},
        {"kategori": "İpucu", "isim": "Ticaret", "kod": "Trading Post"},
    ],
    "empire-earth": [
        {"kategori": "İpucu", "isim": "Çağ Atlama", "kod": "Capitol & Tech"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Wall & Tower"},
    ],
    "civilization-6": [
        {"kategori": "İpucu", "isim": "Turizm", "kod": "Eser & Milli Park"},
        {"kategori": "İpucu", "isim": "Üretim", "kod": "Sanayi Bölgesi"},
    ],
    "cities-skylines": [
        {"kategori": "İpucu", "isim": "Trafik Akışı", "kod": "Kavşak & Toplu Taşıma"},
        {"kategori": "İpucu", "isim": "Bütçe", "kod": "Vergi Dilimleri"},
    ],
    "sims-2": [
        {"kategori": "İpucu", "isim": "Aspiration", "kod": "Platinum Mod"},
        {"kategori": "İpucu", "isim": "Beceri", "kod": "Kitaplık & Ayna"},
    ],
    "mafia-1": [
        {"kategori": "İpucu", "isim": "Free Ride", "kod": "Serbest Mod Görevleri"},
        {"kategori": "İpucu", "isim": "Garaj", "kod": "Araç Koleksiyonu"},
    ],
    "mafia-2": [
        {"kategori": "İpucu", "isim": "Para Kasma", "kod": "Derek Araç Teslimatı"},
        {"kategori": "İpucu", "isim": "Garaj Kopyalama", "kod": "Kapı Önü Park"},
    ],
    "sleeping-dogs": [
        {"kategori": "İpucu", "isim": "Triad XP", "kod": "Çevresel Finisher"},
        {"kategori": "İpucu", "isim": "Altın Statü", "kod": "Jade Statues"},
    ],
    "saints-row-4": [
        {"kategori": "Güç", "isim": "Süper Hız", "kod": "vroom"},
        {"kategori": "Oyun", "isim": "Polis Yok", "kod": "notoriety"},
    ],
    "just-cause-3": [
        {"kategori": "İpucu", "isim": "Wingsuit", "kod": "Di Ravello Teypleri"},
        {"kategori": "İpucu", "isim": "Hava Desteği", "kod": "Rebel Drop"},
    ],
    "watch-dogs-2": [
        {"kategori": "İpucu", "isim": "Takipçi Kasma", "kod": "DedSec Etkinlikleri"},
        {"kategori": "İpucu", "isim": "Gizli Para", "kod": "Harita Çantaları"},
    ],
    "cyberpunk-2077": [
        {"kategori": "İpucu", "isim": "Hızlı Seyahat", "kod": "Data Term Terminaller"},
        {"kategori": "İpucu", "isim": "Siber Donanım", "kod": "Ripperdoc Kapasitesi"},
    ],
    "oblivion": [
        {"kategori": "İpucu", "isim": "Büyü Yapımı", "kod": "Arcane University"},
        {"kategori": "İpucu", "isim": "Hızlı Seviye", "kod": "Acrobatics & Athletics"},
    ],
    "morrowind": [
        {"kategori": "İpucu", "isim": "Eğitmen", "kod": "Skill Trainer"},
        {"kategori": "İpucu", "isim": "Keşif", "kod": "Silt Strider & Guild"},
    ],
    "dragon-age-inquisition": [
        {"kategori": "İpucu", "isim": "Malzeme", "kod": "Val Royeaux Satıcı"},
        {"kategori": "İpucu", "isim": "Etki Puanı", "kod": "War Table & Rifts"},
    ],
    "mass-effect-2": [
        {"kategori": "İpucu", "isim": "Sadakat", "kod": "Ekip Yükseltmeleri"},
        {"kategori": "İpucu", "isim": "Kaynak", "kod": "Zengin Gezegenler"},
    ],
    "doom-eternal": [
        {"kategori": "İpucu", "isim": "Sentinel Crystal", "kod": "Can / Zırh / Cephane"},
        {"kategori": "İpucu", "isim": "Slayer Gates", "kod": "Unmaykr Anahtarı"},
    ],
    "half-life-2": [
        {"kategori": "İpucu", "isim": "Gravity Gun", "kod": "Fizik Bulmacaları"},
        {"kategori": "İpucu", "isim": "Cephane", "kod": "Sandık & Taret"},
    ],
    "half-life-1": [
        {"kategori": "İpucu", "isim": "Siper", "kod": "Taret & Lazer"},
        {"kategori": "İpucu", "isim": "Can", "kod": "HEV Şarj İstasyonu"},
    ],
    "portal-2": [
        {"kategori": "İpucu", "isim": "Co-op", "kod": "Ping & İşaret Sistemi"},
        {"kategori": "İpucu", "isim": "Portal", "kod": "Momentum Geçişi"},
    ],
    "counter-strike-16": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Eco & Force Buy"},
        {"kategori": "İpucu", "isim": "Nişan", "kod": "Crosshair & Recoil"},
    ],
    "terraria": [
        {"kategori": "İpucu", "isim": "Hızlı Maden", "kod": "Mining Potion + Spelunker"},
        {"kategori": "İpucu", "isim": "Ulaşım", "kod": "Pylon Ağı"},
    ],
    "stardew-valley": [
        {"kategori": "İpucu", "isim": "Pasif Gelir", "kod": "Keg / Preserves Jar"},
        {"kategori": "İpucu", "isim": "Seracılık", "kod": "Ancient Fruit"},
    ],
    "factorio": [
        {"kategori": "İpucu", "isim": "Otomasyon", "kod": "Blueprint Kütüphanesi"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Laser Turret Hattı"},
    ],
    "rimworld": [
        {"kategori": "İpucu", "isim": "Koloni", "kod": "Depo & Atölye Yakınlığı"},
        {"kategori": "İpucu", "isim": "Moral", "kod": "Heykel & Güzel Oda"},
    ],
    "total-war-rome-2": [
        {"kategori": "İpucu", "isim": "Savaş Düzeni", "kod": "Testudo & Phalanx"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Ticaret Anlaşmaları"},
    ],
    "mount-and-blade-warband": [
        {"kategori": "İpucu", "isim": "Turnuva", "kod": "Bahis & Şehir"},
        {"kategori": "İpucu", "isim": "Birlik", "kod": "Yükseltme & Moral"},
    ],
    "mount-and-blade-2": [
        {"kategori": "İpucu", "isim": "Kervan & Atölye", "kod": "Şehir Gelir Dengesi"},
        {"kategori": "İpucu", "isim": "Turnuva", "kod": "Bahis & Şehir"},
    ],
    "need-for-speed-most-wanted": [
        {"kategori": "İpucu", "isim": "Bounty", "kod": "Milestone & Pursuit Breakers"},
        {"kategori": "İpucu", "isim": "Araç", "kod": "Kara Liste Yarışları"},
    ],
    "need-for-speed-underground-2": [
        {"kategori": "İpucu", "isim": "Dyno", "kod": "Turbo & Aktarım"},
        {"kategori": "İpucu", "isim": "Yıldız", "kod": "DVD Kapak Çekimleri"},
    ],
    "need-for-speed-carbon": [
        {"kategori": "İpucu", "isim": "Kanyon", "kod": "Drafting & Drift"},
        {"kategori": "İpucu", "isim": "Ekip", "kod": "Blocker / Scout"},
    ],
    "far-cry-3": [
        {"kategori": "İpucu", "isim": "Çanta", "kod": "Hayvan Derisi Avı"},
        {"kategori": "İpucu", "isim": "Karakol", "kod": "Alarm Devre Dışı"},
    ],
    "far-cry-5": [
        {"kategori": "İpucu", "isim": "Prepper Stashes", "kod": "Perk Dergileri"},
        {"kategori": "İpucu", "isim": "Uzmanlar", "kod": "Boomer & Grace"},
    ],
    "assassins-creed-2": [
        {"kategori": "İpucu", "isim": "Villa Geliri", "kod": "Monteriggioni Yenileme"},
        {"kategori": "İpucu", "isim": "Altair Zırhı", "kod": "6 Suikastçi Mührü"},
    ],
    "assassins-creed-brotherhood": [
        {"kategori": "İpucu", "isim": "Borgia Kuleleri", "kod": "Yakın Kule Yakma"},
        {"kategori": "İpucu", "isim": "Lonca", "kod": "Kontrat Görevleri"},
    ],
    "batman-arkham-city": [
        {"kategori": "Kostüm", "isim": "Kostüm Kilidi", "kod": "Sol, Sol, Aşağı, Aşağı, Sol, Sol, Yukarı, Yukarı, Yukarı, Aşağı"},
        {"kategori": "İpucu", "isim": "Riddler Trofileri", "kod": "Riddler Informants"},
    ],
    "borderlands-2": [
        {"kategori": "Ganimet", "isim": "Shift Kodları", "kod": "Extras -> Shift Code"},
        {"kategori": "İpucu", "isim": "Altın Anahtar", "kod": "Sanctuary Sandığı"},
    ],
    "bioshock-infinite": [
        {"kategori": "Mod", "isim": "1999 Modu", "kod": "Yukarı, Yukarı, Aşağı, Aşağı, Sol, Sağ, Sol, Sağ, B, A"},
        {"kategori": "İpucu", "isim": "Infusion", "kod": "Can / Kalkan / Salt"},
    ],
    "dishonored": [
        {"kategori": "İpucu", "isim": "Rune & Bonecharm", "kod": "Heart Takibi"},
        {"kategori": "İpucu", "isim": "Low Chaos", "kod": "Non-Lethal Taktik"},
    ],
    "deus-ex-human-revolution": [
        {"kategori": "İpucu", "isim": "Praxis Kit", "kod": "LIMB Klinikleri"},
        {"kategori": "İpucu", "isim": "Hack", "kod": "Nuke / Stop Worms"},
    ],
    "max-payne-2": [
        {"kategori": "İpucu", "isim": "Bullet Time", "kod": "Siper & Zamanlama"},
        {"kategori": "İpucu", "isim": "Mod", "kod": "Dead Man Walking"},
    ],
    "max-payne-3": [
        {"kategori": "İpucu", "isim": "Altın Silah", "kod": "Bölüm Taraması"},
        {"kategori": "İpucu", "isim": "Last Man Standing", "kod": "Painkiller Stoku"},
    ],
    "hitman-blood-money": [
        {"kategori": "İpucu", "isim": "Silent Assassin", "kod": "Kıyafet & Kaza"},
        {"kategori": "İpucu", "isim": "Rüşvet", "kod": "Notoriety Düşürme"},
    ],
    "left-4-dead-2": [
        {"kategori": "İpucu", "isim": "Takım", "kod": "Adrenalin & Defib"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Pipe Bomb & Bile"},
    ],
    "team-fortress-2": [
        {"kategori": "İpucu", "isim": "Sınıf", "kod": "Spy Check & Uber"},
        {"kategori": "İpucu", "isim": "Eğitim", "kod": "Offline Bot Lobby"},
    ],
    "garrys-mod": [
        {"kategori": "İpucu", "isim": "Araçlar", "kod": "Q Menüsü & Duplicator"},
        {"kategori": "İpucu", "isim": "Fizik", "kod": "Weld & Thruster"},
    ],
    "subnautica": [
        {"kategori": "İpucu", "isim": "Oksijen", "kod": "Brain Coral & Pipe"},
        {"kategori": "İpucu", "isim": "Araç", "kod": "Seamoth / Prawn Mod"},
    ],
    "the-forest": [
        {"kategori": "İpucu", "isim": "Üs", "kod": "Custom Building"},
        {"kategori": "İpucu", "isim": "Mağara", "kod": "Modern Axe & Rebreather"},
    ],
    "valheim": [
        {"kategori": "İpucu", "isim": "Portal", "kod": "Maden Dışı Hızlı Geçiş"},
        {"kategori": "İpucu", "isim": "Yemek", "kod": "3 Farklı Besin"},
    ],
    "terraria-tmod": [
        {"kategori": "İpucu", "isim": "Mod", "kod": "PC Odaklı - İpucu"},
        {"kategori": "İpucu", "isim": "Boss", "kod": "Arena Hazırlığı"},
    ],
    "dont-starve": [
        {"kategori": "İpucu", "isim": "Kış", "kod": "Thermal Stone"},
        {"kategori": "İpucu", "isim": "Akıl Sağlığı", "kod": "Garland & Şapka"},
    ],
    "project-zomboid": [
        {"kategori": "İpucu", "isim": "Sandbox", "kod": "Loot & XP Ayarları"},
        {"kategori": "İpucu", "isim": "Güvenlik", "kod": "Barikat & Sessizlik"},
    ],
    "state-of-decay-2": [
        {"kategori": "İpucu", "isim": "Influence", "kod": "Infestation Temizliği"},
        {"kategori": "İpucu", "isim": "Silah", "kod": "Workshop Tamir"},
    ],
    "dying-light": [
        {"kategori": "İpucu", "isim": "Legend", "kod": "DROPs Teslimatı"},
        {"kategori": "İpucu", "isim": "Hareket", "kod": "Grappling Hook"},
    ],
    "control": [
        {"kategori": "Genel", "isim": "Erişilebilirlik", "kod": "Options -> Gameplay -> Assists"},
        {"kategori": "İpucu", "isim": "Seize", "kod": "Düşman Dönüştürme"},
    ],
    "alan-wake-2": [
        {"kategori": "Genel", "isim": "Yardımcılar", "kod": "Options -> Gameplay"},
        {"kategori": "İpucu", "isim": "Lunchbox", "kod": "Manuscript Sayfaları"},
    ],
    "resident-evil-4-remake": [
        {"kategori": "Bonus", "isim": "Bonus Silahlar", "kod": "CP Mağazası"},
        {"kategori": "İpucu", "isim": "Bıçak", "kod": "Tüccar Yükseltmesi"},
    ],
    "metal-gear-solid-v": [
        {"kategori": "İpucu", "isim": "Fulton", "kod": "Yüksek Seviye Asker"},
        {"kategori": "İpucu", "isim": "S-Rank", "kod": "Gizlilik & Hız"},
    ],
    "xcom-2": [
        {"kategori": "İpucu", "isim": "Taktik", "kod": "Overwatch & Flank"},
        {"kategori": "İpucu", "isim": "Üs", "kod": "Engineer & Scientist"},
    ],
    "crusader-kings-3": [
        {"kategori": "İpucu", "isim": "Hanedan", "kod": "Evlilik & İttifak"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Stewardship"},
    ],
    "europa-universalis-4": [
        {"kategori": "İpucu", "isim": "Diplomasi", "kod": "AE Yönetimi"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Ticaret Merkezi"},
    ],
    "hearts-of-iron-4": [
        {"kategori": "İpucu", "isim": "Üretim", "kod": "Fabrika Verimliliği"},
        {"kategori": "İpucu", "isim": "Lojistik", "kod": "Tedarik Hatları"},
    ],
    "stellaris": [
        {"kategori": "İpucu", "isim": "Araştırma", "kod": "Survey & Anomaly"},
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "District Dengesi"},
    ],
    "football-manager-24": [
        {"kategori": "İpucu", "isim": "Transfer", "kod": "Wonderkids & Scouting"},
        {"kategori": "İpucu", "isim": "Antrenman", "kod": "Maç Hazırlığı"},
    ],
    "fifa-career": [
        {"kategori": "İpucu", "isim": "Akademi", "kod": "Scout Talimatları"},
        {"kategori": "İpucu", "isim": "Kondisyon", "kod": "Rotasyon"},
    ],
    "pes-6": [
        {"kategori": "İpucu", "isim": "Master League", "kod": "Genç Oyuncu"},
        {"kategori": "İpucu", "isim": "Duran Top", "kod": "Falso & Güç"},
    ],
    "rocket-league": [
        {"kategori": "Antrenman", "isim": "Serbest Mod", "kod": "Free Play"},
        {"kategori": "İpucu", "isim": "Boost", "kod": "Küçük Pad Rotası"},
    ],
    "trackmania": [
        {"kategori": "İpucu", "isim": "Viraj", "kod": "İç Apeks"},
        {"kategori": "İpucu", "isim": "Madalya", "kod": "Ghost Analizi"},
    ],
    "euro-truck-simulator-2": [
        {"kategori": "İpucu", "isim": "Gelir", "kod": "Garaj & Şoför"},
        {"kategori": "İpucu", "isim": "Sürüş", "kod": "Cruise Control"},
    ],
    "american-truck-simulator": [
        {"kategori": "İpucu", "isim": "Gelir", "kod": "Çoklu Şoför"},
        {"kategori": "İpucu", "isim": "Ağır Yük", "kod": "Düşük Vites"},
    ],
    "farming-simulator-22": [
        {"kategori": "İpucu", "isim": "Hasat", "kod": "Kontrat Görevleri"},
        {"kategori": "İpucu", "isim": "Fiyat", "kod": "Yüksek Talep Ayı"},
    ],
    "sims-1": [
        {"kategori": "İpucu", "isim": "İlişki", "kod": "Sohbet & Hediye"},
        {"kategori": "İpucu", "isim": "Beceri", "kod": "Kitaplık & Ayna"},
    ],
    "rollercoaster-tycoon-2": [
        {"kategori": "İpucu", "isim": "Park", "kod": "Temizlik & Eğlence"},
        {"kategori": "İpucu", "isim": "Kuyruk", "kod": "Çıkış/Giriş Mesafesi"},
    ],
    "zoo-tycoon-2": [
        {"kategori": "İpucu", "isim": "Habitat", "kod": "Biyom Uyumu"},
        {"kategori": "İpucu", "isim": "Ün", "kod": "5 Yıldız Park"},
    ],
    "stronghold-crusader": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Bira & Ekmek"},
        {"kategori": "İpucu", "isim": "Savunma", "kod": "Hendek & Kule"},
    ],
    "command-and-conquer-generals": [
        {"kategori": "İpucu", "isim": "Ekonomi", "kod": "Supply Center"},
        {"kategori": "İpucu", "isim": "Genel Puan", "kod": "Birim İmhası"},
    ],
    "heroes-of-might-and-magic-3": [
        {"kategori": "İpucu", "isim": "Kahraman", "kod": "Logistics & Pathfinding"},
        {"kategori": "İpucu", "isim": "Kale", "kod": "Erken Ekonomi"},
    ],
    "diablo-2": [
        {"kategori": "İpucu", "isim": "MF Kasma", "kod": "Boss Run"},
        {"kategori": "İpucu", "isim": "Rune", "kod": "Countess Koşusu"},
    ],
    "baldurs-gate-3": [
        {"kategori": "İpucu", "isim": "Kamp", "kod": "Long Rest"},
        {"kategori": "İpucu", "isim": "Diyalog", "kod": "Inspiration"},
    ],
}

for slug, oyun_veri in HILELER.items():
    platformlar = oyun_veri.setdefault("platformlar", {})
    mevcut = platformlar.setdefault("Xbox", [])
    gorulen = {(x.get("kategori", ""), x.get("isim", ""), x.get("kod", "")) for x in mevcut}

    for item in XBOX_TAM_KATALOG.get(slug, []):
        anahtar = (item.get("kategori", ""), item.get("isim", ""), item.get("kod", ""))
        if anahtar not in gorulen:
            mevcut.append(item)
            gorulen.add(anahtar)


@app.route("/")
def anasayfa():
    return render_template_string(HTML_SABLON, hileler=HILELER, oyun=None)

@app.route("/oyun/<slug>")
def oyun_detay(slug):
    oyun = HILELER.get(slug)
    return render_template_string(HTML_SABLON, hileler=HILELER, oyun=oyun)

if __name__ == "__main__":
    app.run(debug=True)

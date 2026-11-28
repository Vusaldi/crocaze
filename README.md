# 🐊 Krokodil Botu (Azərbaycanca)

Telegram qrupları üçün "Krokodil" söz tapmaca oyunu.

## Quraşdırma

1. Telegram-da **@BotFather**-ə yaz, `/newbot` ilə bot yarat və tokeni götür.
2. BotFather-də həmin bot üçün **/setprivacy → Disable** et.
   (Bu olmadan bot qrupda yazılan mesajları görə bilməz və cavabları yoxlaya bilməz.)
3. Asılılıqları quraşdır (Python 3.9+ lazımdır):

   ```bash
   pip install -r requirements.txt
   ```

4. Tokeni mühit dəyişəni kimi ver və botu başlat:

   ```bash
   # Linux / macOS
   export BOT_TOKEN="123456:ABC-sənin-tokenin"
   python bot.py

   # Windows (PowerShell)
   $env:BOT_TOKEN="123456:ABC-sənin-tokenin"
   python bot.py
   ```

5. Botu qrupa əlavə et və `/oyun` yaz.

## Əmrlər

| Əmr | Təsvir |
|-----|--------|
| `/start`, `/qaydalar` | Qaydalar |
| `/oyun` | Yeni raund başlat (yazan aparıcı olur) |
| `/xal` | Qrupun ilk 10 reytinqi |
| `/dayan` | Oyunu dayandır (aparıcı və ya admin) |

## Necə oynanır

- Aparıcı **«Sözə bax»** düyməsini basır, söz yalnız ona açılır.
- Sözü yazmadan izah edir; qalanlar çatda tapmağa çalışır.
- **«Sözü dəyiş»** və **«İmtina»** düymələri də var.
- Sözü ilk tapan 1 xal qazanır və aparıcı olmaq hüququ əldə edir.
- Aparıcı sözü özü yazarsa, raund ləğv olunur.
- Hər raund 5 dəqiqədir (`bot.py`-da `ROUND_SECONDS`).

## Fayllar

- `bot.py` — bot kodu
- `words.py` — söz siyahısı (istədiyin qədər söz əlavə edə bilərsən)
- `scores.json` — xallar (avtomatik yaranır)

Qeyd: Tapılma yoxlaması Azərbaycan hərflərinə toleranslıdır (`ə`↔`e`, `ı`↔`i`, `ş`↔`s` və s.).

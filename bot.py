import os
import random
import requests
from datetime import datetime, timezone, timedelta

ADKAR_LIST = [
    "🌅 **أذكار الصباح:**\nأَصْـبَحْنا وَأَصْـبَحَ المُـلْكُ لله وَالحَمدُ لله ، لا إلهَ إلاّ اللّهُ وَحدَهُ لا شَريكَ لهُ، لهُ المُـلكُ ولهُ الحَمْـد، وهُوَ على كلّ شَيءٍ قدير.",
    "🌆 **أذكار المساء:**\nأَمْسَيْـنا وَأَمْسـى المـلكُ لله وَالحَمدُ لله ، لا إلهَ إلاّ اللّهُ وَحدَهُ لا شَريكَ لهُ، لهُ المُـلكُ ولهُ الحَمْـد، وهُوَ على كلّ شَيءٍ قدير.",
    "✨ **تسبيح:**\nسُبْحَانَ اللَّهِ وَبِحَمْدِهِ ، سُبْحَانَ اللَّهِ الْعَظِيمِ.",
    "🤲 **دعاء:**\nاللَّهُمَّ إِنِّي أَسْأَلُكَ عِلْمًا نَافِعًا، وَرِزْقًا طَيِّبًا، وَعَمَلًا مُتَقَبَّلًا.",
    "🌿 **استغفار:**\nأَسْتَغْفِرُ اللَّهَ الْعَظِيمَ الَّذِي لَا إِلَهَ إِلَّا هُوَ الْحَيُّ الْقَيُّومُ وَأَتُوبُ إِلَيْهِ.",
    "🕌 **الصلاة على النبي:**\nاللَّهُمَّ صَلِّ وَسَلِّمْ وَبَارِكْ عَلَى نَبِيِّنَا مُحَمَّدٍ.",
    "🛡️ **تحصين:**\nبِسـمِ اللهِ الذي لا يَضُـرُّ مَعَ اسمِـهِ شَيءٌ في الأرْضِ وَلا في السّمـاءِ وَهـوَ السّمـيعُ العَلـيم. (ثلاث مرات)",
    "💫 **كنز من كنوز الجنة:**\nلَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ الْعَلِيِّ الْعَظِيمِ."
]

def send_adkar():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise ValueError("يرجى إضافة TELEGRAM_BOT_TOKEN و TELEGRAM_CHAT_ID في GitHub Secrets.")

    dz_time = datetime.now(timezone(timedelta(hours=1)))
    hour = dz_time.hour

    if 5 <= hour < 11:
        selected_zikr = ADKAR_LIST[0]
    elif 16 <= hour < 21:
        selected_zikr = ADKAR_LIST[1]
    else:
        selected_zikr = random.choice(ADKAR_LIST[2:])

    base_domain = "api." + "telegram" + ".org"
    url = f"https://{base_domain}/bot{token}/sendMessage"
    
    payload = {
        "chat_id": chat_id,
        "text": selected_zikr,
        "parse_mode": "Markdown"
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()
    print("تم إرسال الذكر بنجاح!")

if __name__ == "__main__":
    send_adkar()

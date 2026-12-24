# 🤖 Persian FAQ Bot | دستیار پاسخ‌گوی هوشمند فارسی

A retrieval-based customer-support assistant for **Persian** text, built with Python, scikit-learn and Flask.
It finds the closest known question to what a user types (even with typos, slang or Arabic keyboard letters) and returns its answer, or honestly says "I don't know" when the question is off-topic.

> **Author:** Danial Fatemi, Computer Engineering student, University of Kurdistan
> **Course:** Soft Skills & Career Readiness (practical project)

![screenshot](docs/screenshot-web.png)

---

## 🎯 عنوان و هدف پروژه

**دستیار پاسخ‌گوی هوشمند فارسی برای پشتیبانی یک فروشگاه آنلاین**

هدف این پروژه ساخت یک ربات ساده ولی واقعی است. این ربات به پرتکرارترین سؤال‌های مشتریان (ارسال، پرداخت، مرجوعی، حساب کاربری و …) به‌صورت خودکار و ۲۴ ساعته جواب می‌دهد. پروژه بخش «بازیابی» (Retrieval) در سیستم‌های RAG را از پایه پیاده‌سازی می‌کند و با داده فارسی کار می‌کند.

## ❓ مسئله‌ای که پروژه حل می‌کند

- تیم پشتیبانی فروشگاه‌های آنلاین هر روز ده‌ها بار به سؤال‌های تکراری جواب می‌دهد. این کار وقت‌گیر است و خارج از ساعت کاری کسی جواب نمی‌دهد.
- متن فارسی کاربران یکدست نیست. حروف عربی (`ي`، `ك`)، اعداد فارسی، نیم‌فاصله، غلط تایپی و محاوره («چند میشه؟» به‌جای «چقدر است؟») باعث می‌شوند جست‌وجوی ساده کلمه‌ای کار نکند.
- این ربات متن را **نرمال‌سازی** می‌کند، شباهت معنایی-نوشتاری را با **TF-IDF** و **Cosine Similarity** می‌سنجد و فقط وقتی جواب می‌دهد که **مطمئن** باشد. اگر مطمئن نباشد، کاربر را به پشتیبانی انسانی ارجاع می‌دهد.

## 🛠 ابزارها و فناوری‌ها

| ابزار | کاربرد در پروژه |
|---|---|
| **Python 3.10+** | زبان اصلی |
| **scikit-learn** | ساخت بردارهای TF-IDF (کلمه‌ای و n-gram حرفی) و محاسبه Cosine Similarity |
| **SciPy** | کنار هم گذاشتن ماتریس‌های ویژگی (sparse) |
| **Flask** | رابط وب چت و API با خروجی JSON |
| **pytest** | تست خودکار |
| **Git / GitHub** | کنترل نسخه و انتشار |

## ⚙️ نحوه نصب و اجرا

```bash
# 1) دریافت پروژه
git clone https://github.com/danialfatemi/persian-faq-bot.git
cd persian-faq-bot

# 2) ساخت محیط مجازی (اختیاری ولی توصیه‌شده)
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate

# 3) نصب کتابخانه‌ها
pip install -r requirements.txt
```

**اجرای نسخه وب:**
```bash
python -m faqbot.web
# سپس مرورگر را باز کنید: http://127.0.0.1:5000
```

**اجرا در ترمینال:**
```bash
python cli.py
```

**استفاده از API:**
```bash
curl -X POST http://127.0.0.1:5000/api/ask \
     -H "Content-Type: application/json" \
     -d '{"question": "هزینه ارسال چقدره؟"}'
```

**تست و ارزیابی:**
```bash
pytest          # ۷ تست واحد
python evaluate.py   # دقت روی سؤال‌هایی که ربات قبلاً ندیده
```

## 📁 ساختار فایل‌ها

```
persian-faq-bot/
├── faqbot/
│   ├── __init__.py        # معرفی پکیج
│   ├── normalizer.py      # یکسان‌سازی متن فارسی (حروف عربی، اعداد، نیم‌فاصله، علائم)
│   ├── bot.py             # هسته ربات: TF-IDF + Cosine Similarity + آستانه اطمینان
│   └── web.py             # اپلیکیشن Flask: صفحه چت و API
├── data/
│   ├── faq.json           # پایگاه دانش: ۲۰ موضوع، هر کدام با چند شکل از سؤال
│   └── test_questions.json# ۲۲ سؤال جدید برای ارزیابی (شامل ۲ سؤال نامرتبط)
├── tests/test_bot.py      # تست‌های خودکار
├── docs/                  # تصویر خروجی و نتیجه ارزیابی
├── cli.py                 # نسخه ترمینالی
├── evaluate.py            # سنجش دقت
└── requirements.txt
```

## 🧠 ربات چطور کار می‌کند؟

1. **نرمال‌سازی:** `هزينه ارسال ك ۱۲` به `هزینه ارسال ک 12` تبدیل می‌شود. نیم‌فاصله، اعراب و علائم حذف می‌شوند.
2. **برداری‌سازی:** هر سؤال با دو نوع ویژگی به بردار تبدیل می‌شود:
   - **کلمه‌ای (۱ و ۲ کلمه‌ای):** می‌فهمد کدام کلمات مهم‌اند. کلمات پرتکرار بی‌اهمیت حذف می‌شوند.
   - **حرفی (n-gram ۲ تا ۴ حرفی):** در برابر غلط تایپی و تفاوت پسوندها مقاوم است («رمزمو» و «رمزم»).
3. **مقایسه:** با Cosine Similarity نزدیک‌ترین سؤال شناخته‌شده پیدا می‌شود.
4. **تصمیم:** اگر امتیاز از آستانه `0.20` بیشتر باشد جواب داده می‌شود، وگرنه پیام «نمی‌دانم» و ارجاع به پشتیبانی.

## 📊 نتیجه ارزیابی

روی ۲۲ سؤالی که در داده آموزش **نبودند** (با غلط املایی، محاوره و دو سؤال کاملاً نامرتبط):

| معیار | نتیجه |
|---|---|
| دقت کلی | **۲۰ از ۲۲ (۹۱٪)** |
| تشخیص سؤال نامرتبط | ۱ از ۲ |

خروجی کامل در [`docs/evaluation-output.txt`](docs/evaluation-output.txt) است.

## 🚧 محدودیت‌ها و برنامه توسعه

- روش TF-IDF «معنای» کلمات را نمی‌فهمد. مثلاً «شکسته رسیده» را به «خراب رسیده» وصل نمی‌کند. **قدم بعدی:** استفاده از Embedding معنایی (مثل مدل‌های چندزبانه Sentence-Transformers) و یک Vector Database.
- **قدم بعد از آن:** اتصال به یک مدل زبانی (LLM) تا جواب پیدا‌شده را طبیعی‌تر بازنویسی کند. این یعنی تکمیل یک سیستم **RAG** کامل.
- اتصال به ربات تلگرام و ذخیره سؤال‌های بی‌پاسخ برای بهبود پایگاه دانش.

## 📄 مجوز

MIT. داده‌های `data/faq.json` نمونه و ساختگی‌اند و به فروشگاه واقعی تعلق ندارند.

---
**Contact:** [LinkedIn](https://www.linkedin.com/in/danialfatemi) · [GitHub](https://github.com/danialfatemi) · danialfatemi3@gmail.com

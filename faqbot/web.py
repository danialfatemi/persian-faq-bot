"""A small Flask web app: a chat page plus a JSON API.

Run with:  python -m faqbot.web   then open http://127.0.0.1:5000
API:       POST /api/ask   {"question": "..."}
"""

from flask import Flask, jsonify, render_template_string, request

from .bot import FAQBot

app = Flask(__name__)
bot = FAQBot()

PAGE = """<!doctype html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>دستیار پاسخ‌گوی فروشگاه</title>
<style>
 body{font-family:Vazirmatn,Tahoma,sans-serif;background:#eef2f7;margin:0;display:flex;justify-content:center}
 .box{width:min(560px,100%);background:#fff;margin:24px;border-radius:14px;box-shadow:0 4px 18px #0001;display:flex;flex-direction:column;height:85vh}
 header{background:#12355b;color:#fff;padding:14px 18px;border-radius:14px 14px 0 0;font-weight:bold}
 #log{flex:1;overflow:auto;padding:14px}
 .m{max-width:80%;padding:9px 13px;border-radius:12px;margin:6px 0;line-height:1.7}
 .u{background:#12355b;color:#fff;margin-left:auto}
 .b{background:#eef2f7;margin-right:auto}
 .s{font-size:11px;color:#777;margin-top:3px}
 form{display:flex;gap:8px;padding:12px;border-top:1px solid #eee}
 input{flex:1;padding:10px;border:1px solid #ccd;border-radius:8px;font:inherit}
 button{background:#1f8a5b;color:#fff;border:0;border-radius:8px;padding:0 18px;font:inherit;cursor:pointer}
</style></head><body><div class="box">
<header>🤖 دستیار پاسخ‌گوی فروشگاه نمونه</header>
<div id="log"><div class="m b">سلام! درباره ارسال، پرداخت، مرجوعی یا حساب کاربری بپرسید.</div></div>
<form id="f"><input id="q" placeholder="سؤال خود را بنویسید..." autocomplete="off"><button>ارسال</button></form>
</div><script>
const log=document.getElementById('log'),q=document.getElementById('q');
function add(t,c,s){const d=document.createElement('div');d.className='m '+c;d.textContent=t;
 if(s){const e=document.createElement('div');e.className='s';e.textContent=s;d.appendChild(e)}
 log.appendChild(d);log.scrollTop=log.scrollHeight}
document.getElementById('f').onsubmit=async e=>{e.preventDefault();const t=q.value.trim();if(!t)return;
 add(t,'u');q.value='';
 const r=await fetch('/api/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:t})});
 const j=await r.json();
 add(j.answer,'b',j.found?`دسته: ${j.category} | اطمینان: ${Math.round(j.score*100)}٪`:'');};
</script></body></html>"""


@app.get("/")
def index():
    return render_template_string(PAGE)


@app.post("/api/ask")
def ask():
    question = (request.get_json(silent=True) or {}).get("question", "")
    a = bot.ask(question)
    return jsonify(answer=a.text, score=round(a.score, 3), found=a.found,
                   category=a.category, matched_question=a.matched_question)


if __name__ == "__main__":
    app.run(debug=False)

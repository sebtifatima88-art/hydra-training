"""
هدف تدريبي محلي لتجربة Hydra - شغّله على جهازك فقط (localhost)
----------------------------------------------------------------
لا تشغّل هذا على سيرفر متصل بالإنترنت أو شبكة عامة. هذا للتعلم الشخصي فقط.

التشغيل:
    pip install flask --break-system-packages
    python login_target.py

بعدها الصفحة تشتغل على:  http://127.0.0.1:5000
اليوزر: admin
الباسورد الصحيح موجود داخل wordlist.txt (جرب تلقاه بـ Hydra بدل ما تقرأه هنا)
"""

from flask import Flask, request, Response

app = Flask(__name__)

# بيانات الدخول الصحيحة (هدف التمرين: تكتشفها بـ Hydra من wordlist.txt)
VALID_USER = "admin"
VALID_PASS = "Falcon#2024"

LOGIN_PAGE = """
&lt;!DOCTYPE html&gt;
&lt;html lang="ar" dir="rtl"&gt;
&lt;head&gt;&lt;meta charset="utf-8"&gt;&lt;title&gt;هدف تدريبي - تسجيل دخول&lt;/title&gt;&lt;/head&gt;
&lt;body style="font-family:sans-serif;max-width:360px;margin:60px auto"&gt;
&lt;h2&gt;هدف تدريبي (localhost)&lt;/h2&gt;
&lt;form method="POST" action="/login"&gt;
  &lt;label&gt;اسم المستخدم&lt;br&gt;&lt;input name="username"&gt;&lt;/label&gt;&lt;br&gt;&lt;br&gt;
  &lt;label&gt;كلمة المرور&lt;br&gt;&lt;input name="password" type="password"&gt;&lt;/label&gt;&lt;br&gt;&lt;br&gt;
  &lt;button type="submit"&gt;دخول&lt;/button&gt;
&lt;/form&gt;
&lt;/body&gt;&lt;/html&gt;
"""

@app.route("/", methods=["GET"])
def index():
    return Response(LOGIN_PAGE, mimetype="text/html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    if username == VALID_USER and password == VALID_PASS:
        return "Welcome admin - login successful", 200
    return "Invalid credentials", 401

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

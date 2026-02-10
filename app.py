from flask import Flask, render_template, request, jsonify
import random
import string
import requests
import time

app = Flask(__name__)

# قائمة حروف لتوليد اليوزرات
chars = string.ascii_lowercase + string.digits + "._"

def is_available(username):
    url = f"https://www.instagram.com/{username}/"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    try:
        r = requests.get(url, headers=headers, timeout=5)
        # 404 تعني الصفحة غير موجودة = احتمال كبير أن اليوزر متاح
        return r.status_code == 404
    except:
        return False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/hunt')
def hunt():
    start_char = request.args.get("char", "a").lower()
    length = int(request.args.get("len", 4))
    
    # محاولة توليد يوزر واحد متاح
    found = False
    attempts = 0
    while not found and attempts < 10: # فحص حتى 10 يوزرات في الطلب الواحد
        attempts += 1
        username = start_char + ''.join(random.choice(chars) for _ in range(length - len(start_char)))
        
        if is_available(username):
            # توليد بيانات وهمية مقترحة
            email = f"{username}{random.randint(10,99)}@gmail.com"
            password = ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(8)) + "!"
            return jsonify({
                "status": "success",
                "username": username,
                "email": email,
                "password": password,
                "available": True
            })
            
    return jsonify({"status": "failed", "available": False})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)

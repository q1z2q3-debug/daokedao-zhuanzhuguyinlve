import os, qrcode
URL = "https://github.com/q1z2q3-debug/daokedao-qiyinlve/releases/download/apk-v0.1.0/daokedao-qiyinlve-v0.1.0.apk"
os.makedirs("docs/assets/apk-qr", exist_ok=True)
q = qrcode.QRCode(box_size=10, border=8, error_correction=qrcode.constants.ERROR_CORRECT_M)
q.add_data(URL); q.make(fit=True)
n = q.modules_count + 16
bs = max(10, -(-1000 // n))
q.make_image(fill_color="black", back_color="white").resize((n * bs, n * bs), 0).save("docs/assets/apk-qr/yj.png")
print("qr ok", q.modules_count, n * bs)

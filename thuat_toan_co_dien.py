"""
🐍 ANTT — THUẬT TOÁN CỔ ĐIỂN
  • Caesar, Monoalphabetic, Vigenère, Playfair, Railfence, OTP
Chạy: python3 thuat_toan_co_dien.py
"""


# ============================================================
# 1. CAESAR CIPHER
# ============================================================
def caesar_encrypt(text, k):
    """C = (P + k) mod 26"""
    r = ""
    for c in text.upper():
        if "A" <= c <= "Z":
            r += chr((ord(c) - 65 + k) % 26 + 65)
        else:
            r += c
    return r


def caesar_decrypt(cipher, k):
    """P = (C - k) mod 26"""
    return caesar_encrypt(cipher, -k)


def caesar_bruteforce(cipher):
    print("  Brute-force:")
    for k in range(1, 26):
        print(f"    k={k:2d}: {caesar_decrypt(cipher, k)}")


# ============================================================
# 2. VIGENÈRE CIPHER
# ============================================================
def vigenere_encrypt(text, key):
    """Cᵢ = (Pᵢ + Kᵢ) mod 26"""
    r, ki = "", 0
    key = key.upper()
    for c in text.upper():
        if "A" <= c <= "Z":
            s = ord(key[ki % len(key)]) - 65
            r += chr((ord(c) - 65 + s) % 26 + 65)
            ki += 1
        else:
            r += c
    return r


def vigenere_decrypt(cipher, key):
    """Pᵢ = (Cᵢ - Kᵢ) mod 26"""
    r, ki = "", 0
    key = key.upper()
    for c in cipher.upper():
        if "A" <= c <= "Z":
            s = ord(key[ki % len(key)]) - 65
            r += chr((ord(c) - 65 - s) % 26 + 65)
            ki += 1
        else:
            r += c
    return r


# ============================================================
# 3. PLAYFAIR CIPHER
# ============================================================
def _pf_matrix(key):
    """Tạo ma trận 5×5 (I/J gộp)"""
    seen = set()
    m = []
    for c in key.upper().replace("J", "I") + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if c not in seen and "A" <= c <= "Z":
            seen.add(c)
            m.append(c)
    return [m[i * 5 : (i + 1) * 5] for i in range(5)]


def _pf_prepare(text):
    """Chuẩn bị: chèn X, chẵn hoá"""
    t = text.upper().replace("J", "I")
    r, i = "", 0
    while i < len(t):
        r += t[i]
        if i + 1 < len(t) and t[i] == t[i + 1]:
            r += "X"
        elif i + 1 < len(t):
            r += t[i + 1]
            i += 1
        else:
            r += "X"
        i += 1
    return r


def _pf_find(m, c):
    for r in range(5):
        for col in range(5):
            if m[r][col] == c:
                return r, col


def playfair_encrypt(text, key):
    m, t = _pf_matrix(key), _pf_prepare(text)
    r = ""
    for i in range(0, len(t), 2):
        a, b = t[i], t[i + 1]
        r1, c1 = _pf_find(m, a)
        r2, c2 = _pf_find(m, b)
        if r1 == r2:
            r += m[r1][(c1 + 1) % 5] + m[r2][(c2 + 1) % 5]
        elif c1 == c2:
            r += m[(r1 + 1) % 5][c1] + m[(r2 + 1) % 5][c2]
        else:
            r += m[r1][c2] + m[r2][c1]
    return r


def playfair_decrypt(cipher, key):
    m = _pf_matrix(key)
    r = ""
    for i in range(0, len(cipher), 2):
        a, b = cipher[i], cipher[i + 1]
        r1, c1 = _pf_find(m, a)
        r2, c2 = _pf_find(m, b)
        if r1 == r2:
            r += m[r1][(c1 - 1) % 5] + m[r2][(c2 - 1) % 5]
        elif c1 == c2:
            r += m[(r1 - 1) % 5][c1] + m[(r2 - 1) % 5][c2]
        else:
            r += m[r1][c2] + m[r2][c1]
    return r


# ============================================================
# 4. MONOALPHABETIC CIPHER
# ============================================================
import random
import string

def mono_generate_key():
    """Tạo bảng ánh xạ ngẫu nhiên (permutation 26 ký tự)"""
    alpha = list(string.ascii_uppercase)
    shuffled = alpha[:]
    random.shuffle(shuffled)
    return dict(zip(alpha, shuffled))

def mono_encrypt(text, key_map):
    """C = f(P): thay từng ký tự bằng ký tự trong bảng"""
    return "".join(key_map.get(c, c) for c in text.upper())

def mono_decrypt(cipher, key_map):
    """P = f⁻¹(C): dùng bảng nghịch đảo"""
    inv_map = {v: k for k, v in key_map.items()}
    return "".join(inv_map.get(c, c) for c in cipher.upper())

def mono_frequency_attack(cipher, n=50):
    """Giả lập tấn công frequency: chỉ hiển thị top n ciphertext chars"""
    from collections import Counter
    letters = [c for c in cipher.upper() if 'A' <= c <= 'Z']
    freq = Counter(letters).most_common(n)
    print(f"  Top {min(n, len(freq))} ký tự xuất hiện nhiều nhất:")
    # Tiếng Anh: E > T > A > O > I > N > S > H > R > D > L > C > U > M ...
    eng_freq = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
    for i, (ch, count) in enumerate(freq[:10]):
        guess = eng_freq[i] if i < len(eng_freq) else "?"
        print(f"    {ch}: {count} lần → có thể là '{guess}'")

# ============================================================
# 5. RAILFENCE CIPHER
# ============================================================
def railfence_encrypt(text, rails):
    """Mã hoá Railfence: viết ziczac, đọc theo hàng"""
    if rails <= 1:
        return text
    fence = [[] for _ in range(rails)]
    row, step = 0, 1
    for c in text:
        fence[row].append(c)
        if row == 0:
            step = 1
        elif row == rails - 1:
            step = -1
        row += step
    return "".join("".join(r) for r in fence)

def railfence_decrypt(cipher, rails):
    """Giải mã Railfence: tính độ dài mỗi hàng, điền ngược"""
    if rails <= 1:
        return cipher
    n = len(cipher)
    # Tạo pattern ziczac để tính số ký tự mỗi hàng
    rows_len = [0] * rails
    row, step = 0, 1
    for _ in range(n):
        rows_len[row] += 1
        if row == 0:
            step = 1
        elif row == rails - 1:
            step = -1
        row += step
    # Chia ciphertext theo độ dài từng hàng
    idx = 0
    fence = []
    for rlen in rows_len:
        fence.append(list(cipher[idx:idx+rlen]))
        idx += rlen
    # Đọc theo ziczac
    result = []
    row, step = 0, 1
    for _ in range(n):
        result.append(fence[row].pop(0))
        if row == 0:
            step = 1
        elif row == rails - 1:
            step = -1
        row += step
    return "".join(result)

# ============================================================
# 6. ONE-TIME PAD (OTP)
# ============================================================
def otp_encrypt(text, key):
    """OTP: Cᵢ = Pᵢ ⊕ Kᵢ (trên bytes)"""
    if len(key) < len(text):
        return "LỖI: Khoá ngắn hơn plaintext!"
    p = text.encode()
    k = key.encode()[:len(p)]
    return bytes(p[i] ^ k[i] for i in range(len(p)))

def otp_decrypt(cipher, key):
    """OTP: Pᵢ = Cᵢ ⊕ Kᵢ (trên bytes)"""
    if len(key) < len(cipher):
        return "LỖI: Khoá ngắn hơn cipher!"
    return bytes(cipher[i] ^ key.encode()[i] for i in range(len(cipher)))

def otp_demo_text(text, key):
    """OTP trên text (chữ hoa, mod 26)"""
    if len(key) < len(text):
        return "LỖI: Khoá ngắn hơn plaintext!"
    t = [ord(c)-65 for c in text.upper() if 'A' <= c <= 'Z']
    k = [ord(c)-65 for c in key.upper() if 'A' <= c <= 'Z']
    if len(k) < len(t):
        return "LỖI: Khoá (chữ cái) ngắn hơn plaintext!"
    c = [(t[i] + k[i]) % 26 for i in range(len(t))]
    p = [(c[i] - k[i]) % 26 for i in range(len(c))]
    return {
        'cipher_text': "".join(chr(x+65) for x in c),
        'plain_back': "".join(chr(x+65) for x in p)
    }

# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 55)
    print("🐍 THUẬT TOÁN CỔ ĐIỂN")
    print("=" * 55)

    # Caesar
    print("\n" + "─" * 55)
    print("📌 CAESAR")
    print("─" * 55)
    p = "HELLO"
    c = caesar_encrypt(p, 3)
    print(f"  P={p}, k=3 → C={c} → P={caesar_decrypt(c, 3)}")
    caesar_bruteforce("KHOOR")

    # Vigenère
    print("\n" + "─" * 55)
    print("📌 VIGENÈRE")
    print("─" * 55)
    p, k = "HELLO", "KEY"
    c = vigenere_encrypt(p, k)
    print(f"  P={p}, key={k}")
    print(f"  C={c}")
    print(f"  P={vigenere_decrypt(c, k)}")

    # Playfair
    print("\n" + "─" * 55)
    print("📌 PLAYFAIR")
    print("─" * 55)
    p, k = "HELLO", "PLAYFAIR"
    c = playfair_encrypt(p, k)
    d = playfair_decrypt(c, k)
    print(f"  P={p}, key={k}")
    print(f"  C={c}")
    print(f"  P={d}")

    # Monoalphabetic
    print("\n" + "─" * 55)
    print("📌 MONOALPHABETIC")
    print("─" * 55)
    key = mono_generate_key()
    p = "HELLO WORLD"
    c = mono_encrypt(p, key)
    d = mono_decrypt(c, key)
    print(f"  Key: {dict(list(key.items())[:5])}...")
    print(f"  P={p}")
    print(f"  C={c}")
    print(f"  P={d}")
    print(f"  Frequency attack:")
    mono_frequency_attack(c, 10)

    # Railfence
    print("\n" + "─" * 55)
    print("📌 RAILFENCE")
    print("─" * 55)
    p, k = "HELLOWORLD", 3
    c = railfence_encrypt(p, k)
    d = railfence_decrypt(c, k)
    print(f"  P={p}, rails={k}")
    print(f"  C={c}")
    print(f"  P={d}")

    # OTP
    print("\n" + "─" * 55)
    print("📌 ONE-TIME PAD")
    print("─" * 55)
    p, k = "HELLO", "XMCKL"  # key dài = plaintext
    result = otp_demo_text(p, k)
    print(f"  P={p}, key={k}")
    print(f"  C={result['cipher_text']}")
    print(f"  P={result['plain_back']}")
    print(f"  🥇 An toàn tuyệt đối — nếu key thực sự ngẫu nhiên và dùng 1 lần!")

    print("\n" + "=" * 55)
    print("✅ HOÀN THÀNH")
    print("=" * 55)

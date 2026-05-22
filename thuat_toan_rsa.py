"""
🐍 ANTT — THUẬT TOÁN RSA & CHỮ KÝ SỐ
  • RSA: tạo khoá, mã hoá, giải mã
  • Euclid mở rộng tìm d
  • Chữ ký số: ký + xác thực
  • Chế độ --nhanh: nhập số liệu nhanh khi thi
Chạy: python3 thuat_toan_rsa.py
       python3 thuat_toan_rsa.py --nhanh
"""

import sys

# ============================================================
# 1. EUCLID MỞ RỘNG
# ============================================================
def gcd_extended(a, b):
    """
    Thuật toán Euclid mở rộng.
    Trả về (gcd, x, y) sao cho ax + by = gcd
    
    Ví dụ: gcd_extended(35, 216)
           → (1, -37, 6)  vì 35×(-37) + 216×6 = 1
    """
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = gcd_extended(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

# ============================================================
# 2. TẠO KHOÁ RSA
# ============================================================
def rsa_keygen(p, q, e):
    """
    Tạo khoá RSA từ p, q, e.
    
    Bước 1: n = p × q
    Bước 2: φ(n) = (p-1)(q-1)
    Bước 3: Chọn e: gcd(e, φ(n)) = 1  (người dùng nhập)
    Bước 4: d = e⁻¹ mod φ(n)  (Euclid mở rộng)
    
    Trả về dict chứa tất cả thông số.
    """
    n = p * q
    phi = (p - 1) * (q - 1)
    
    # Tìm d: e×d ≡ 1 (mod φ)
    gcd, x, _ = gcd_extended(e, phi)
    if gcd != 1:
        return {'error': f'gcd(e, φ) = {gcd} ≠ 1 — e không hợp lệ!'}
    
    d = x % phi
    
    return {
        'p': p, 'q': q,
        'n': n, 'phi': phi,
        'e': e, 'd': d,
        'public': (n, e),
        'private': (n, d)
    }

# ============================================================
# 3. MÃ HOÁ & GIẢI MÃ
# ============================================================
def rsa_encrypt(P, n, e):
    """C = P^e mod n"""
    return pow(P, e, n)

def rsa_decrypt(C, n, d):
    """P = C^d mod n"""
    return pow(C, d, n)

# ============================================================
# 4. CHỮ KÝ SỐ
# ============================================================
def rsa_sign(M, n, d):
    """
    Ký số: Sig = hash(M)^d mod n
    hash giả: M mod n (đảm bảo hash < n)
    """
    H = M % n
    Sig = pow(H, d, n)
    return Sig, H

def rsa_verify(M, Sig, n, e):
    """
    Xác thực: hash(M) == Sig^e mod n
    """
    H1 = M % n
    H2 = pow(Sig, e, n)
    return H1 == H2, H1, H2

# ============================================================
# 5. IN BẢNG SO SÁNH
# ============================================================
def in_bang_so_sanh():
    print("""
  ┌─────────────────────────────────────────────────────────┐
  │           MÃ HOÁ RSA  vs  CHỮ KÝ SỐ RSA                  │
  ├──────────────────────────┬──────────────────────────────┤
  │     MÃ HOÁ               │     CHỮ KÝ SỐ                 │
  ├──────────────────────────┼──────────────────────────────┤
  │ Alice mã hoá bằng        │ Alice ký bằng                │
  │ PUBLIC của Bob           │ PRIVATE của Alice             │
  ├──────────────────────────┼──────────────────────────────┤
  │ Bob giải mã bằng         │ Bob xác thực bằng            │
  │ PRIVATE của Bob          │ PUBLIC của Alice              │
  ├──────────────────────────┼──────────────────────────────┤
  │ Mục đích: BÍ MẬT         │ Mục đích: XÁC THỰC          │
  │                          │          TOÀN VẸN            │
  │                          │          CHỐNG CHỐI          │
  └──────────────────────────┴──────────────────────────────┘

  📌 CÔNG THỨC NHỚ:
    Mã hoá:     C = P^e mod n     P = C^d mod n
    Chữ ký:     Sig = H^d mod n   H = Sig^e mod n

  📌 CÁCH NHỚ KHOÁ:
    "Mã hoá = bọc quà bằng khoá mở (Public) của người nhận"
    "Chữ ký = đóng dấu bằng khoá riêng (Private) của mình"
  """)

# ============================================================
# 6. CHUYỂN CHỮ → SỐ (cho đầu vào dạng text)
# ============================================================
def text_to_numbers(text, mode='A0'):
    """
    Chuyển chuỗi chữ thành danh sách số.
    
    mode='A0':  A=0, B=1, ..., Z=25  (giống bài tập cổ điển)
    mode='A1':  A=1, B=2, ..., Z=26
    mode='ascii': dùng ord() — ASCII decimal
    """
    result = []
    for c in text.upper():
        if 'A' <= c <= 'Z':
            if mode == 'A0':
                result.append(ord(c) - 65)        # A=0
            elif mode == 'A1':
                result.append(ord(c) - 64)        # A=1
            elif mode == 'ascii':
                result.append(ord(c))             # ASCII
    return result

def numbers_to_text(nums, mode='A0'):
    """Chuyển danh sách số ngược lại thành chữ."""
    result = ""
    for n in nums:
        if mode == 'A0':
            result += chr(n + 65)
        elif mode == 'A1':
            result += chr(n + 64)
        elif mode == 'ascii':
            result += chr(n)
    return result

def rsa_encrypt_text(text, n, e, mode='A0'):
    """Mã hoá RSA với đầu vào là chữ: chuyển mỗi ký tự → số → C"""
    nums = text_to_numbers(text, mode)
    results = []
    for p in nums:
        if p >= n:
            results.append(f"⚠️ '{chr(p+65)}'={p} >= n={n}")
        else:
            results.append(rsa_encrypt(p, n, e))
    return nums, results

def rsa_decrypt_text(C_list, n, d, mode='A0'):
    """Giải mã RSA và chuyển ngược lại thành chữ"""
    nums = []
    for c in C_list:
        if isinstance(c, int):
            nums.append(rsa_decrypt(c, n, d))
    return numbers_to_text(nums, mode)

# ============================================================
# 6. DEMO
# ============================================================
def demo():
    print("=" * 55)
    print("🐍 RSA & CHỮ KÝ SỐ")
    print("=" * 55)

    # --- RSA keygen ---
    print("\n" + "─" * 55)
    print("📌 TẠO KHOÁ RSA")
    print("─" * 55)

    test_cases = [
        (13, 19, 35, 50, "Test 1"),
        (7, 13, 5, 42, "Test 2"),
        (11, 17, 7, 88, "Test 3"),
    ]

    for p, q, e, P, label in test_cases:
        print(f"\n  🔹 {label}: p={p}, q={q}, e={e}, P={P}")
        keys = rsa_keygen(p, q, e)
        if 'error' in keys:
            print(f"    ❌ {keys['error']}")
            continue

        n, phi, d = keys['n'], keys['phi'], keys['d']
        print(f"    n = {p}×{q} = {n}")
        print(f"    φ(n) = ({p}-1)({q}-1) = {phi}")
        print(f"    d = {e}⁻¹ mod {phi} = {d}   (vì {e}×{d} = {e*d} = {e*d//phi}×{phi} + 1)")

        C = rsa_encrypt(P, n, e)
        P_back = rsa_decrypt(C, n, d)
        print(f"    C = {P}^{e} mod {n} = {C}")
        print(f"    P = {C}^{d} mod {n} = {P_back}")
        print(f"    ✅" if P_back == P else "    ❌")
        print(f"    Public:  ({n}, {e})")
        print(f"    Private: ({n}, {d})")

    # --- Chữ ký số ---
    print("\n" + "─" * 55)
    print("📌 CHỮ KÝ SỐ RSA")
    print("─" * 55)

    keys = rsa_keygen(13, 19, 35)
    M = 12345
    Sig, H = rsa_sign(M, keys['n'], keys['d'])
    print(f"\n  🔸 ALICE — KÝ:")
    print(f"    Tin nhắn M = {M}")
    print(f"    Hash giả H(M) = M mod n = {M} mod {keys['n']} = {H}")
    print(f"    Chữ ký Sig = {H}^{keys['d']} mod {keys['n']} = {Sig}")
    print(f"    Gửi: (M={M}, Sig={Sig})")

    valid, H1, H2 = rsa_verify(M, Sig, keys['n'], keys['e'])
    print(f"\n  🔸 BOB — XÁC THỰC:")
    print(f"    hash(M') = {H1}")
    print(f"    Sig^e mod n = {Sig}^{keys['e']} mod {keys['n']} = {H2}")
    if valid:
        print(f"    ✅ H₁ == H₂ — Chữ ký hợp lệ! Alice đã gửi, tin nhắn nguyên vẹn.")
    else:
        print(f"    ❌ Không hợp lệ!")

    # --- Bảng so sánh ---
    print("\n" + "─" * 55)
    print("📌 SO SÁNH MÃ HOÁ vs CHỮ KÝ SỐ")
    print("─" * 55)
    in_bang_so_sanh()

    # --- RSA mã hoá chữ ---
    print("\n" + "─" * 55)
    print("📌 RSA MÃ HOÁ CHỮ (TEXT → SỐ → MÃ HOÁ)")
    print("─" * 55)

    keys = rsa_keygen(13, 19, 35)  # n=247
    text = "HELLO"
    print(f"\n  🔹 Test: p=13, q=19 → n=247")
    print(f"  Plaintext: '{text}'")

    for mode_name, mode_key in [("A=0..25", "A0"), ("A=1..26", "A1"), ("ASCII", "ascii")]:
        print(f"\n  ├─ Kiểu {mode_name}:")
        nums, Cs = rsa_encrypt_text(text, keys['n'], keys['e'], mode_key)
        C_ints = [c for c in Cs if isinstance(c, int)]
        plain_back = rsa_decrypt_text(C_ints, keys['n'], keys['d'], mode_key)

        print(f"  │  Text → Số: {dict(zip(list(text.upper()), nums))}")
        print(f"  │  Cipher: {Cs}")
        if all(isinstance(c, int) for c in Cs):
            decrypted = rsa_decrypt_text(Cs, keys['n'], keys['d'], mode_key)
            print(f"  │  Giải mã → Text: '{decrypted}' {'✅' if decrypted == text.upper() else '❌'}")
        else:
            print(f"  │  ⚠️ Có ký tự >= n (cần n lớn hơn)")

    print(f"\n  💡 Lưu ý: Nếu số của ký tự >= n, cần chọn p, q lớn hơn!")
    print(f"     Ví dụ: ASCII 'Z'=90, cần n > 90")

    print("\n" + "=" * 55)
    print("✅ HOÀN THÀNH")
    print("=" * 55)

# ============================================================
# 7. CHẾ ĐỘ NHANH — DÙNG KHI THI
# ============================================================
def tinh_nhanh():
    """
    Nhập p, q, e, P → tính n, φ, d, C, P_back ngay lập tức.
    P có thể là số hoặc chữ (tự động convert A=0..25).
    Gọi với: python3 thuat_toan_rsa.py --nhanh
    """
    print("\n🔢 NHẬP SỐ LIỆU RSA:")
    try:
        p = int(input("  p = "))
        q = int(input("  q = "))
        e = int(input("  e = "))

        keys = rsa_keygen(p, q, e)
        if 'error' in keys:
            print(f"\n  ❌ {keys['error']}")
            return

        n, phi, d = keys['n'], keys['phi'], keys['d']

        # Hỏi P — có thể là số hoặc chữ
        P_input = input(f"  P (số hoặc chữ, n={n}): ").strip()

        # Kiểm tra: nếu là số → xử lý số, nếu là chữ → convert
        try:
            P = int(P_input)
            is_text = False
        except ValueError:
            is_text = True
            P_text = P_input.upper()
            # Hỏi mode chuyển đổi
            mode_input = input("  Kiểu số (A0/A1/ascii) [mặc định ascii]: ").strip().lower()
            mode = mode_input if mode_input in ('A0', 'A1', 'ascii') else 'ascii'

            if mode == 'ascii':
                nums = text_to_numbers(P_text, 'ascii')
                print(f"  Chuyển '{P_text}' → {dict(zip(list(P_text), nums))} (ASCII)")
            else:
                nums = text_to_numbers(P_text, mode)
                print(f"  Chuyển '{P_text}' → {dict(zip(list(P_text), nums))} ({mode})")

            # Kiểm tra có số nào >= n không
            bad = [f"'{P_text[i]}'={nums[i]}" for i in range(len(nums)) if nums[i] >= n]
            if bad:
                print(f"\n  ⚠️ LỖI: {', '.join(bad)} >= n={n}")
                print(f"  → Chọn p, q lớn hơn hoặc dùng mode khác!")
                return

        print(f"\n{'='*40}")
        print(f"✅ KẾT QUẢ:")
        print(f"{'='*40}")
        print(f"  n = {n}")
        print(f"  φ(n) = {phi}")
        print(f"  d = {d}")
        print(f"  Public key : ({n}, {e})")
        print(f"  Private key: ({n}, {d})")
        print(f"  ─────────────────────")

        if is_text:
            # Mã hoá từng ký tự (thực chất là ký số RSA)
            print(f"  KÝ SỐ TỪNG KÝ TỰ (dùng private key d={d}):")
            sigs = []
            for ch, p_val in zip(P_text, nums):
                sig = rsa_encrypt(p_val, n, d)  # Si = Mi^d mod n
                sigs.append(sig)
                # Xác thực ngược
                Mi_back = rsa_decrypt(sig, n, e)  # Mi' = Si^e mod n
                if mode == 'ascii':
                    ch_back = chr(Mi_back) if 32 <= Mi_back <= 126 else '?'
                else:
                    ch_back = chr(Mi_back + 65) if 0 <= Mi_back <= 25 else '?'
                ok = "✅" if Mi_back == p_val else "❌"
                print(f"    '{ch}'({p_val:3d}) → Sig={sig:3d} → Mi'={Mi_back:3d} → '{ch_back}' {ok}")

            # Xác thực tất cả
            print(f"\n  ✅ XÁC THỰC TOÀN BỘ:")
            all_ok = True
            for i, (ch, p_val) in enumerate(zip(P_text, nums)):
                Mi_back = rsa_decrypt(sigs[i], n, e)
                if Mi_back != p_val:
                    all_ok = False
                    print(f"    ❌ '{ch}': Mi={p_val}, Mi'={Mi_back}")
            if all_ok:
                print(f"    Tất cả {len(nums)} ký tự đều khớp! Chữ ký hợp lệ ✅")
        else:
            C = rsa_encrypt(P, n, e)
            P_back = rsa_decrypt(C, n, d)
            print(f"  C = {P}^{e} mod {n} = {C}")
            print(f"  P = {C}^{d} mod {n} = {P_back}")
            print(f"  {'✅ Giải mã đúng!' if P_back == P else '❌ LỖI!'}")

        # Hỏi có muốn ký số không
        print(f"\n  ─────────────────────")
        print(f"  📝 CHỮ KÝ SỐ:")
        M_input = input("  Nhập M (số, hoặc nhấn Enter để bỏ qua): ").strip()
        if M_input:
            M = int(M_input)
            if M > 0:
                Sig, H = rsa_sign(M, n, d)
                print(f"  Hash giả: H(M) = {H}")
                print(f"  Chữ ký: Sig = {Sig}")

                valid, H1, H2 = rsa_verify(M, Sig, n, e)
                print(f"  Xác thực: {'✅ Hợp lệ!' if valid else '❌ Không hợp lệ!'}")

    except KeyboardInterrupt:
        print("\n  ⏹ Đã huỷ.")
    except Exception as e:
        print(f"\n  ❌ Lỗi: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--nhanh":
        tinh_nhanh()
    else:
        demo()

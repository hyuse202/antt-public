"""
🐍 ANTT — THUẬT TOÁN DES & 3DES
  • DES: cấu trúc Feistel, key schedule, mô phỏng
  • 2DES: Meet-in-the-Middle
  • 3DES: E-D-E, so sánh khoá
Chạy: python3 thuat_toan_des.py
"""

# ============================================================
# 1. THÔNG SỐ DES
# ============================================================
def des_thong_so():
    print("""
  ┌─────────────────────────────────────────┐
  │         DES — THÔNG SỐ                   │
  ├────────────────┬────────────────────────┤
  │ Block size     │ 64 bit                  │
  │ Key size (thô) │ 64 bit (8 parity)       │
  │ Key size (thực)│ 56 bit                  │
  │ Cấu trúc       │ Feistel network          │
  │ Số vòng        │ 16                      │
  │ Mỗi vòng xử lý │ 32 bit (nửa block)      │
  │ Subkey/vòng    │ 48 bit (PC-2 từ 56)     │
  │ S-box          │ 8 hộp, 6→4 bit mỗi hộp  │
  └────────────────┴────────────────────────┘
  """)

# ============================================================
# 2. MÔ PHỎNG 1 VÒNG FEISTEL
# ============================================================
def feistel_round(L, R, subkey):
    """
    1 vòng Feistel:
      Lᵢ = Rᵢ₋₁
      Rᵢ = Lᵢ₋₁ ⊕ f(Rᵢ₋₁, Kᵢ)
    """
    # f(R, K) đơn giản hoá: R XOR K (không phải S-box thật)
    f_out = R ^ subkey
    return R, L ^ f_out

# ============================================================
# 3. MÔ PHỎNG DES 16 VÒNG
# ============================================================
def des_mo_phong(P_64, K_56):
    """
    Mô phỏng DES 16 vòng trên số 64-bit
    (đơn giản hoá — minh hoạ cấu trúc)
    
    P_64: plaintext 64-bit (int)
    K_56: key 56-bit (int)
    """
    # Tách L₀ (32 bit trái) và R₀ (32 bit phải)
    L = (P_64 >> 32) & 0xFFFFFFFF
    R = P_64 & 0xFFFFFFFF

    for vong in range(16):
        # Tạo subkey đơn giản: dịch và cắt
        subkey = (K_56 >> ((vong * 2) % 48)) & 0xFFFFFFFF
        L, R = feistel_round(L, R, subkey)

    # Vòng cuối: KHÔNG swap L-R, áp dụng IP⁻¹
    # (đơn giản hoá: chỉ kết hợp)
    C = (L << 32) | R
    return C

# ============================================================
# 4. DOUBLE DES & MEET-IN-THE-MIDDLE
# ============================================================
def double_des_giai_thich():
    print("""
  ┌───────────────────────────────────────────────┐
  │         DOUBLE DES (2DES)                     │
  ├───────────────────────────────────────────────┤
  │  C = E(K₂, E(K₁, P))                          │
  │                                               │
  │  Độ phức tạp kỳ vọng: 2¹¹²  (56×2)           │
  │  Độ phức tạp thực tế:   2⁵⁷                  │
  │                                               │
  │  🎯 MEET-IN-THE-MIDDLE ATTACK:                │
  │                                               │
  │  Bước 1: Mã hoá P với mọi K₁                 │
  │          → bảng (giá_trị_giữa, K₁)  [2⁵⁶]     │
  │                                               │
  │  Bước 2: Giải mã C với mọi K₂                │
  │          → tra bảng                     [2⁵⁶]  │
  │                                               │
  │  Bước 3: Trùng → (K₁, K₂)                     │
  │                                               │
  │  Tổng: 2⁵⁶ + 2⁵⁶ = 2⁵⁷  (time-memory trade) │
  └───────────────────────────────────────────────┘
  """)

def mitm_demo(P, C, K1_dung, K2_dung):
    """Demo Mini-MITM với không gian khoá nhỏ (4 bit = 16 khoá)"""
    
    def fake_encrypt(P_int, K):
        return (P_int + K) % 256  # giả lập mã hoá
    
    def fake_decrypt(C_int, K):
        return (C_int - K) % 256  # giả lập giải mã

    print(f"\n  Phân tích:")
    print(f"  P={P:3d} ──E(K₁)──► M ──E(K₂)──► C={C:3d}")
    
    # Bước 1: lập bảng forward (mã hoá P với mọi K₁)
    bang = {}
    for k1 in range(16):
        mid = fake_encrypt(P, k1)
        bang[mid] = k1
    print(f"  Bước 1: Mã hoá P với 16 K₁ → bảng ({len(bang)} giá trị M)")

    # Bước 2: tra bảng backward (giải mã C với mọi K₂)
    tim_thay = False
    for k2 in range(16):
        mid = fake_decrypt(C, k2)
        if mid in bang:
            k1 = bang[mid]
            if not tim_thay:
                print(f"  Bước 2: Giải mã C với 16 K₂ → tra bảng")
                print(f"  ✅ Tìm thấy K₁={k1}, K₂={k2}  (M={mid})")
                tim_thay = True
            if k1 == K1_dung and k2 == K2_dung:
                print(f"  🎯 (K₁={k1}, K₂={k2}) là cặp đúng!")

    print(f"\n  Độ phức tạp: 16 + 16 = 32 phép tính")
    print(f"  Thay vì brute-force: 16×16 = 256 phép tính")
    print(f"  Tốc độ nhanh gấp 8 lần!")

# ============================================================
# 5. TRIPLE DES (3DES)
# ============================================================
def triple_des_thong_tin():
    print("""
  ┌───────────────────────────────────────────────┐
  │         TRIPLE DES (3DES)                     │
  ├───────────────────────────────────────────────┤
  │  Công thức (EDE):                             │
  │    C = E(K₃, D(K₂, E(K₁, P)))                │
  │                                               │
  │  Tại sao E-D-E thay vì E-E-E?                 │
  │  → Tương thích ngược DES:                     │
  │    Nếu K₁=K₂=K₃ → 3DES = DES!                 │
  │                                               │
  │  Các chế độ khoá:                             │
  │  ┌─────────┬────────────┬──────────┐          │
  │  │ Chế độ  │ Quan hệ    │ An toàn  │          │
  │  ├─────────┼────────────┼──────────┤          │
  │  │ 3-key   │ K₁≠K₂≠K₃   │ 168 bit  │          │
  │  │ 2-key   │ K₁=K₃≠K₂   │ ~80 bit  │          │
  │  │ 1-key   │ K₁=K₂=K₃   │ 56 bit   │          │
  │  └─────────┴────────────┴──────────┘          │
  └───────────────────────────────────────────────┘
  """)

# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 55)
    print("🐍 THUẬT TOÁN DES & 3DES")
    print("=" * 55)

    # Thông số
    des_thong_so()

    # Mô phỏng DES
    print("─" * 55)
    print("📌 DES MÔ PHỎNG (16 vòng Feistel)")
    print("─" * 55)
    P = 0x1234567890ABCDEF
    K = 0x133457799BBCDFF1  # 56-bit
    C = des_mo_phong(P, K)
    print(f"  P = 0x{P:016X}")
    print(f"  K = 0x{K:016X}")
    print(f"  C = 0x{C:016X}")
    print("  (Đơn giản hoá — minh hoạ cấu trúc Feistel)")

    # 2DES + MITM
    print("\n" + "─" * 55)
    print("📌 2DES & MEET-IN-THE-MIDDLE")
    print("─" * 55)
    double_des_giai_thich()

    print("  📍 DEMO MINI MITM (khoá 4-bit = 16 giá trị):")
    P_demo, K1, K2 = 0x0B, 0x07, 0x0E
    C_demo = ((P_demo + K1) % 256 + K2) % 256
    print(f"  P={P_demo:3d}, K₁={K1:3d}, K₂={K2:3d}")
    print(f"  C = ((P+K₁)%256 + K₂)%256 = {C_demo:3d}")
    mitm_demo(P_demo, C_demo, K1, K2)

    # 3DES
    print("\n" + "─" * 55)
    print("📌 3DES")
    print("─" * 55)
    triple_des_thong_tin()

    print("\n" + "=" * 55)
    print("✅ HOÀN THÀNH")
    print("=" * 55)

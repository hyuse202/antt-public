# 📚 ANTT — TỔNG HỢP ÔN THI GIỮA KỲ

> Nội dung: Classical Ciphers → DES → 3DES → RSA → Chữ ký số
> (Bỏ AES — không nằm trong phạm vi thi)

---

# 🅰️ PHẦN 1: MẬT MÃ CỔ ĐIỂN

## 1.1 Caesar Cipher

| Thuộc tính | Giá trị |
|:---|:---|
| Loại | Substitution (thay thế) — monoalphabetic |
| Khoá | Số nguyên k ∈ [1, 25] |
| Công thức | C = (P + k) mod 26 |
| Giải mã | P = (C − k) mod 26 |
| Độ an toàn | Rất yếu — chỉ 25 khoá, brute-force dễ dàng |

## 1.2 Vigenère Cipher

| Thuộc tính | Giá trị |
|:---|:---|
| Loại | Substitution — **polyalphabetic** (khoá thay đổi) |
| Công thức | Cᵢ = (Pᵢ + Kᵢ) mod 26 |
| Giải mã | Pᵢ = (Cᵢ − Kᵢ) mod 26 |
| Tấn công | Kasiski + Index of Coincidence → tìm độ dài khoá |

```
Plaintext:  A T T A C K
Khoá:       L E M O N L
            ↓ ↓ ↓ ↓ ↓ ↓
Ciphertext: L X X O P V
```

## 1.3 Playfair Cipher

| Thuộc tính | Giá trị |
|:---|:---|
| Loại | Substitution — **digraph** (từng cặp 2 ký tự) |
| Ma trận | **5×5** — I/J gộp 1 ô hoặc bỏ J |
| Cách tạo | Điền từ khoá trước, còn lại là alphabet |

**Cách mã hoá 2 ký tự (P₁, P₂):**

```
Cùng hàng → dịch phải 1 (cuối → đầu)
Cùng cột → dịch xuống 1 (cuối → đầu)
Khác → hình chữ nhật: lấy cùng hàng, đổi cột
```

## 1.4 Monoalphabetic Cipher (tổng quát)

| Thuộc tính | Giá trị |
|:---|:---|
| Loại | Substitution — **monoalphabetic** (mỗi ký tự → 1 ký tự khác qua permutation) |
| Khoá | Bảng ánh xạ 26 ký tự (hoán vị bất kỳ của bảng chữ cái) |
| Số khoá | **26! ≈ 2⁸⁸** — rất lớn, không thể brute-force |
| Công thức | C = f(P) với f : A→Z là song ánh |
| Giải mã | P = f⁻¹(C) |
| Tấn công | **Frequency analysis** — dùng tần suất xuất hiện của chữ cái trong ngôn ngữ (E, T, A, O,... trong tiếng Anh) |

> **Caesar là trường hợp đặc biệt** của Monoalphabetic, với f là dịch chuyển cố định.

## 1.5 Railfence Cipher

| Thuộc tính | Giá trị |
|:---|:---|
| Loại | **Transposition** (hoán vị) — không thay đổi ký tự, chỉ đổi vị trí |
| Cơ chế | Viết chữ theo đường ziczac xuống các "hàng rào" (rails) rồi đọc theo hàng |
| Khoá | Số hàng rào (số rails) k |

**Ví dụ với Plaintext = "HELLO WORLD", k = 3:**

```
H . . . O . . . R . . .    → H O R
. E . L . W . D .        → E L W D
. . L . . . O . . .        → L O

→ Ciphertext: HOR ELWD LO   (đọc lần lượt từng hàng)
```

**Cách giải mã:** Dùng số rails và độ dài cipher để tính số ký tự mỗi hàng, rồi điền ngược lại.

## 1.6 One-Time Pad (OTP)

| Thuộc tính | Giá trị |
|:---|:---|
| Loại | **Stream cipher** — mã hoá từng bit/ký tự |
| Khoá | **Dài bằng plaintext** — ngẫu nhiên tuyệt đối |
| Công thức | Cᵢ = Pᵢ ⊕ Kᵢ  (XOR từng bit) |
| Giải mã | Pᵢ = Cᵢ ⊕ Kᵢ |
| **Độ an toàn** | **🥇 Perfect Secrecy (Shannon)** — an toàn tuyệt đối! |

### Điều kiện để OTP an toàn tuyệt đối:
1. **Khoá thực sự ngẫu nhiên** (không phải pseudo-random)
2. **Khoá dài bằng hoặc hơn plaintext**
3. **Không bao giờ dùng lại khoá** (one-time!)
4. **Khoá phải bí mật tuyệt đối**

> ⚠️ Nếu dùng lại khoá: **C₁ ⊕ C₂ = (P₁⊕K) ⊕ (P₂⊕K) = P₁ ⊕ P₂** — mất hoàn toàn bảo mật!

## 1.7 So sánh Classical Ciphers

| Cipher | Loại | Đơn vị | Khoá | Cách phá |
|:---|:---|:---|:---|:---|
| Caesar | Monoalphabetic | 1 ký tự | 1 số (25) | Brute-force |
| Monoalphabetic | Monoalphabetic | 1 ký tự | hoán vị 26 (26!) | Frequency analysis |
| Vigenère | **Poly**alphabetic | 1 ký tự | 1 từ | Kasiski + IC |
| Playfair | Digraph | 2 ký tự | 1 từ | Frequency bi-gram |
| Railfence | **Transposition** | toàn bộ | số rails | Anagramming |
| **OTP** | Stream | 1 bit | **dài = P** | **🥇 Không thể phá** |

---

# 🅱️ PHẦN 2: DES (Data Encryption Standard)

## 2.1 Thông số cơ bản

| Tham số | Giá trị |
|:--------|:--------|
| Block size | **64 bit** |
| Key size (thô) | 64 bit (8 parity) |
| Key size (thực) | **56 bit** |
| Cấu trúc | **Feistel network** |
| Số vòng | **16** |
| Mỗi vòng xử lý | **32 bit** (nửa block) |

## 2.2 Cấu trúc Feistel

```
INPUT: 64-bit block
    │
    ▼
┌───────────────┐
│ IP (Initial   │  ← hoán vị 64 bit
│ Permutation)  │
└───────┬───────┘
        │
   ┌────┴────┐
   │ L₀=32b  │ R₀=32b
   └────┬────┘
        │
   Vòng 1 → 16:
        │
   Lᵢ = Rᵢ₋₁
   Rᵢ = Lᵢ₋₁ ⊕ f(Rᵢ₋₁, Kᵢ)
        │
   ┌────┴────┐      ← KHÔNG swap L-R ở vòng cuối!
   │ L₁₆     │ R₁₆
   └────┬────┘
        │
┌───────┴───────┐
│ IP⁻¹ (Inverse │  ← hoán vị ngược → 64 bit output
│ Permutation)  │
└───────────────┘
```

## 2.3 Hàm f trong DES (cốt lõi)

```
Rᵢ₋₁ (32 bit)
    │
    ▼
┌───────────┐
│ E-box     │  ← Expansion: 32 → 48 bit
│ (mở rộng) │
└─────┬─────┘
      │
      ▼
  48 bit R' ⊕ Kᵢ (48 bit)
      │
      ▼
┌───────────┐
│ S-box ×8  │  ← 8 hộp, mỗi hộp: 6→4 bit
│ S₁...S₈   │  → 48 bit → 32 bit
└─────┬─────┘
      │
      ▼
┌───────────┐
│ P-box     │  ← hoán vị cố định
│ (hoán vị) │
└─────┬─────┘
      │
      ▼
  32 bit → f(Rᵢ₋₁, Kᵢ)
```

**S-box:** 8 hộp, mỗi hộp là bảng **4×16**
- Bit 1&6 → chọn hàng (0-3)
- Bit 2-5 → chọn cột (0-15)
- Output: số 4 bit tương ứng

## 2.4 Lịch khoá DES (Key Schedule)

```
Khoá 64 bit (8 parity bit ở vị trí 8, 16, ..., 64)
    │
    ▼
┌──────────────┐
│ PC-1         │  ← bỏ 8 parity bit → 56 bit
│ (Permuted    │
│  Choice 1)   │
└──────┬───────┘
       │
   ┌───┴───┐
   │ C₀ 28b│ D₀ 28b
   └───┬───┘
       │
    Vòng 1→16: dịch trái Cᵢ, Dᵢ
    Vòng 1,2,9,16: dịch 1 bit
    Vòng còn lại: dịch 2 bit
       │
       ▼
┌──────────────┐
│ PC-2         │  ← chọn 48 từ 56 bit
│ (Permuted    │
│  Choice 2)   │
└──────┬───────┘
       │
   Subkey Kᵢ (48 bit)
```

## 2.5 Điểm yếu của DES

1. **Khoá 56 bit** — brute-force khả thi (Deep Crack 1998, $250k, 56 giờ)
2. **Weak keys** — 4 khoá làm K₁=K₂=...=K₁₆ (mã hoá 2 lần ra lại bản rõ)
   - 0x0000000000000000, 0xFFFFFFFFFFFFFFFF, ...
3. **Semi-weak keys** — 6 cặp khoá, K của cặp này = K' của cặp kia
4. **DES là deterministic** — cùng P + cùng K → cùng C (không có IV)

## 2.6 Double DES (2DES)

| Công thức | An toàn kỳ vọng | An toàn thực tế |
|:---|:---:|:---:|
| C = E(K₂, E(K₁, P)) | 2¹¹² | **2⁵⁷** |

### Meet-in-the-Middle Attack

```
Bước 1: Mã hoá P với mọi K₁ → bảng (giá_trị → K₁)   [2⁵⁶]
Bước 2: Giải mã C với mọi K₂ → tra bảng               [2⁵⁶]
Bước 3: Trùng → tìm được (K₁, K₂)                     [2⁵⁶ + 2⁵⁶ = 2⁵⁷]

Time-memory tradeoff: tốn bộ nhớ 2⁵⁶ entry
```

## 2.7 Triple DES (3DES)

### 3DES-EDE (Encrypt-Decrypt-Encrypt)

```
C = E(K₃, D(K₂, E(K₁, P)))
```

### Các chế độ khoá

| Chế độ | Quan hệ | Độ an toàn |
|:---|:---|:---:|
| **3-key** | K₁ ≠ K₂ ≠ K₃ | **168 bit** |
| **2-key** | K₁ = K₃ ≠ K₂ | ~**80 bit** (MITM nâng cao) |
| **1-key** | K₁ = K₂ = K₃ | 56 bit (tương thích DES) |

**Tại sao E-D-E?** → Tương thích ngược DES: nếu K₁=K₂=K₃ → E(D(E(P))) = E(P) = DES

---

# 🅲 PHẦN 3: MẬT MÃ KHOÁ CÔNG KHAI

## 3.1 Symmetric vs Asymmetric

| | 🔑 Symmetric | 🔑 Asymmetric |
|:---|:---|:---|
| Số khoá | **1 khoá** | **2 khoá** (Public + Private) |
| Ví dụ | DES, 3DES, AES | RSA, Diffie-Hellman |
| Tốc độ | ⚡ Nhanh | 🐢 Chậm (1000×) |
| Dùng cho | Dữ liệu lớn | Trao đổi khoá, chữ ký số |

**Cách nhớ:**
- **Sym** = cùng → **1** chìa khoá
- **Asym** = không cùng → **2** chìa khoá

## 3.2 RSA — Rivest-Shamir-Adleman

### Tạo khoá

```
1. Chọn p, q (số nguyên tố lớn)
2. n = p × q                                → public
3. φ(n) = (p-1)(q-1)                        → bí mật
4. Chọn e ∈ [3, φ(n)-1]: gcd(e, φ(n)) = 1  → public (thường 65537)
5. d = e⁻¹ mod φ(n)                         → private
   (e×d ≡ 1 mod φ(n))

Public key:  (n, e)
Private key: (n, d)
```

### Mã hoá & Giải mã

```
Mã hoá:  C = P^e mod n
Giải mã: P = C^d mod n
```

### Tính d bằng Euclid mở rộng

Ví dụ: p=7, q=13, e=5

```
n = 7×13 = 91
φ(n) = 6×12 = 72

Tìm d sao cho 5×d ≡ 1 (mod 72)

Euclid:
72 = 14×5 + 2
 5 =  2×2 + 1
 2 =  2×1 + 0

Thế ngược:
1 = 5 - 2×2
  = 5 - 2×(72 - 14×5)
  = 5 - 2×72 + 28×5
  = 29×5 - 2×72

d = 29  ✅
Kiểm tra: 5×29 = 145 = 2×72 + 1
```

### Các tấn công RSA

| Tấn công | Cách phòng |
|:---|:---|
| **Phân tích n→p,q** | n ≥ 2048 bit |
| **Cube root** (e=3, P³<n) | e=65537 + **padding** |
| **Blinding** (giả mạo chữ ký) | **Hash trước khi ký** |
| **Common modulus** (cùng n) | Không dùng chung n |

---

# 🅳 PHẦN 4: CHỮ KÝ SỐ (DIGITAL SIGNATURE)

## 4.1 Vấn đề chữ ký số giải quyết

| Vấn đề | Ý nghĩa |
|:---|:---|
| **Xác thực (Authentication)** | Đúng người gửi |
| **Toàn vẹn (Integrity)** | Không bị sửa trên đường |
| **Chống chối bỏ (Non-repudiation)** | Người gửi không thể chối |

## 4.2 "Ngược" RSA — chữ ký số

| | Mã hoá RSA | Chữ ký số RSA |
|:---|:---|:---|
| Người gửi dùng | **Public của người NHẬN** để mã hoá | **Private của MÌNH** để ký |
| Người nhận dùng | **Private của MÌNH** để giải mã | **Public của người GỬI** để xác thực |
| Mục đích | Bí mật | Xác thực + toàn vẹn + chống chối |

## 4.3 Quy trình ký và xác thực

### Ký (Sign)

```
Message M
    │
    ▼
┌───────────┐
│ H = hash(M)│  ← SHA-256 tạo message digest
└─────┬─────┘
      │
      ▼
┌───────────┐
│ Sig = H^d │  ← RSA ký bằng Private key
│  mod n    │
└─────┬─────┘
      │
 Gửi: M + Sig
```

### Xác thực (Verify)

```
Nhận: M' + Sig
    │
    ├── hash(M') → H₁
    ├── Sig^e mod n → H₂
    │
    └── H₁ == H₂ ?
          ├── YES ✅ → Xác thực thành công
          └── NO  ❌ → Giả mạo hoặc bị sửa
```

## 4.4 Tại sao phải hash trước khi ký?

| Lý do | Giải thích |
|:---|:---|
| ✅ **Giảm kích thước** | Tin nhắn dài → hash 256 bit → ký nhanh |
| ✅ **Chống Blinding** | Không hash, kẻ gian tạo chữ ký giả bằng toán |
| ✅ **Tốc độ** | RSA chậm — hash nhanh |

---

# 🅴 PHẦN 5: BẢNG TỔNG KẾT NHANH

## Các con số quan trọng

| Thuật toán | Block | Key | Vòng | Loại |
|:---|:---:|:---:|:---:|:---:|
| DES | 64 | 56 | 16 | Symmetric-Feistel |
| 3DES | 64 | 112/168 | 48 (16×3) | Symmetric-Feistel |
| RSA | — | 1024-4096 | — | Asymmetric |

## Công thức cần nhớ

```
DES:
  Lᵢ = Rᵢ₋₁
  Rᵢ = Lᵢ₋₁ ⊕ f(Rᵢ₋₁, Kᵢ)

RSA:
  n = p×q
  φ(n) = (p-1)(q-1)
  C = P^e mod n
  P = C^d mod n
  e×d ≡ 1 mod φ(n)

Chữ ký số:
  Sig = H^d mod n          (ký)
  H == Sig^e mod n         (xác thực)

Symmetric = 1 khoá
Asymmetric = 2 khoá (Public + Private)
```

## Mối quan hệ khoá — dễ nhầm nhất!

```
MÃ HOÁ:                                   CHỮ KÝ SỐ:
Alice ──Public(Bob)──► Cipher ──Private(Bob)──► Bob     Alice ──Private(Alice)──► Sig ──Public(Alice)──► Bob
       ▲ mã hoá bằng PUBLIC của Bob ▲              ▲ ký bằng PRIVATE của mình ▲   ▲ xác thực bằng PUBLIC của Alice ▲

CÁCH NHỚ:
"Mã hoá → bọc quà = lấy ổ khoá mở (Public) của người nhận → chỉ người nhận có chìa (Private) mở được"
"Chữ ký → đóng dấu = lấy dấu riêng (Private) của mình → ai cũng có tem đối chiếu (Public) để kiểm tra"
```

---

> Chúc anh Hyuse thi tốt! 💪😊

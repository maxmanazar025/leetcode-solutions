# 705. Design HashSet

![Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e) ![Hashing](https://img.shields.io/badge/Topic-Hash%20Table%20%2F%20Design-3b82f6) ![O(1) avg](https://img.shields.io/badge/Time-O(1)%20avg-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/design-hashset/) · 📄 [solution.py](solution.py)

## Masala

Tayyor hash jadvallardan (`set`, `dict`) foydalanmasdan butun sonlar to'plamini (HashSet) yozing:

- `add(key)` — `key` ni qo'shadi.
- `remove(key)` — `key` bo'lsa, o'chiradi.
- `contains(key)` — `key` to'plamda bormi, `true`/`false` qaytaradi.

Cheklovlar: `0 <= key <= 10^6`, jami ko'pi bilan `10^4` ta chaqiruv.

## Input/Output tahlili

```text
operations = ["MyHashSet", "add", "add", "contains", "contains", "add", "contains", "remove", "contains"]
arguments  = [[],          [1],   [2],   [1],        [3],        [2],   [2],        [2],      [2]]
output     = [null,        null,  null,  true,       false,      null,  true,       null,     false]
```

`__init__`, `add` va `remove` hech narsa qaytarmaydi (`-> None`), shuning uchun outputda `null` turadi.

| # | Chaqiruv | Bucket (`key % 769`) | To'plam | Natija |
|---|----------|----------------------|---------|--------|
| 0 | `MyHashSet()` | — | `{}` | `null` |
| 1 | `add(1)` | 1 | `{1}` | `null` |
| 2 | `add(2)` | 2 | `{1, 2}` | `null` |
| 3 | `contains(1)` | 1 | `{1, 2}` | `true` |
| 4 | `contains(3)` | 3 — bo'sh bucket | `{1, 2}` | `false` |
| 5 | `add(2)` | 2 — allaqachon bor, takror qo'shilmaydi | `{1, 2}` | `null` |
| 6 | `contains(2)` | 2 | `{1, 2}` | `true` |
| 7 | `remove(2)` | 2 | `{1}` | `null` |
| 8 | `contains(2)` | 2 | `{1}` | `false` |

## Yechim: Buckets + Separate Chaining

```text
_buckets (769 ta)          key % 769
┌─────┐
│  0  │ → [0, 769, 1538]   ← to'qnashuvlar (collision) bitta zanjirda
│  1  │ → [1]
│  2  │ → [2]
│ ... │
│ 768 │ → []
└─────┘
```

1. `_hash(key) = key % len(buckets)` kalitni bucket indeksiga aylantiradi.
2. Har bir bucket — oddiy `list`. Bir xil indeksga tushgan kalitlar shu listda ketma-ket turadi (**separate chaining**).
3. `add`, `remove`, `contains` faqat **bitta bucket** ichida ishlaydi.
4. Elementlar soni bucketlar sonining 75% idan oshsa (**load factor > 0.75**), jadval `2m + 1` ga kattalashadi va barcha kalitlar qayta joylashtiriladi (**rehash**). Shu bilan zanjirlar qisqa qoladi.

### OOP dizayn qarorlari

- **`_hash` alohida metod.** Hash funksiyasini almashtirish (masalan, multiplicative hashing) qolgan kodga tegmaydi.
- **Boshlang'ich sig'im 769 — tub son.** `key % prime` ketma-ket yoki bir xil qadamli kalitlarni bucketlarga teksroq taqsimlaydi.
- **`remove` "swap with last + pop" usulida.** `list.remove` elementdan keyingi hammasini siljitadi. Set uchun tartib muhim emas, shuning uchun o'chiriladigan elementni oxirgisi bilan almashtirib, `pop()` qilamiz.
- **`__slots__` va `_size`** xotirani tejaydi va `__len__` ni O(1) qiladi.
- **Muqobil yechim:** `10^6 + 1` uzunlikdagi boolean massiv. U O(1) ishlaydi, lekin kalitlar soniga qaramay doim ~1 MB+ xotira oladi va diapazon cheklangan bo'lsagina ishlaydi. Bucket yechimi umumiy hash jadvalning haqiqiy ishlash prinsipini ko'rsatadi.

## ⚠️ `is` va `in` operatorlarining farqi

Bu masalada ko'p uchraydigan xato:

```python
# ❌ Noto'g'ri
def contains(self, key: int) -> bool:
    bucket = self._buckets[self._hash(key)]
    return key is list          # doim False!

# ✅ To'g'ri
def contains(self, key: int) -> bool:
    return key in self._buckets[self._hash(key)]
```

- **`is` — identiklik (identity).** Ikki nom **aynan bitta obyekt**ga ishora qiladimi (`id(a) == id(b)`)? `key is list` butun son `key` ni `list` **turi obyektining o'zi** bilan solishtiradi. Ular hech qachon bitta obyekt emas, shuning uchun natija doim `False`. Kodda bucket umuman tekshirilmaydi.
- **`in` — a'zolik (membership).** `key in bucket` bucket elementlarini `==` bilan solishtirib chiqadi. Bizga aynan shu kerak.
- **`isinstance`** — tur tekshiruvi. Agar "`key` list turidami?" degan savol bo'lsa, to'g'ri yozuv `isinstance(key, list)`, `key is list` emas.
- **Butun sonlarda `is` ning ayyorligi.** CPython `-5..256` oralig'idagi sonlarni keshlaydi, shuning uchun `a is b` kichik sonlarda "tasodifan" `True` chiqishi mumkin, katta sonlarda esa (masalan, `1000`) kutilmaganda `False` bo'ladi. **Qiymatlarni doim `==` yoki `in` bilan solishtiring.** `is` faqat `None`, `True`/`False` kabi singletonlar uchun (`x is None`).

## Murakkablik

| Operatsiya | O'rtacha | Eng yomon holat | Izoh |
|-----------|---------|-----------------|------|
| `add` | O(1) amortized | O(n) | Rehash O(n), lekin kam uchraydi va insertlar orasida taqsimlanadi |
| `remove` | O(1) | O(n) | Hamma kalit bitta bucketga tushsa |
| `contains` | O(1) | O(n) | Xuddi shunday |
| Xotira | O(n + m) | — | n kalit + m bucket |

## Muhim xulosalar

- Hash jadval = **massiv + hash funksiyasi + collision strategiyasi + resize siyosati**. Python'ning `dict`/`set` i ham shu g'oyalar ustiga qurilgan (u open addressing ishlatadi).
- O(1) o'rtacha holat uchun: to'qnashuvlarni kamaytiring (yaxshi hash, tub sig'im) va load factor oshganda kengaytiring.
- `is` — identiklik, `==` — tenglik, `in` — a'zolik. Ularni almashtirish sintaktik xato bermaydi, faqat jim noto'g'ri natija beradi.

## Ishga tushirish

```bash
python solution.py
# 705 Design HashSet: all checks passed
```

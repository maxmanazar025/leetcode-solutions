# 706. Design HashMap

![Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e) ![Hash](https://img.shields.io/badge/Topic-Hash%20Table-3b82f6) ![O(1)](https://img.shields.io/badge/Time-O(1)%20avg-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/design-hashmap/) · 📄 [solution.py](solution.py)

## Masala

Tayyor hash jadval kutubxonalarisiz **HashMap** yarating.

- `MyHashMap()` — bo'sh map yaratadi.
- `put(key, value)` — juftlikni qo'shadi. Kalit allaqachon bor bo'lsa, qiymatini yangilaydi.
- `get(key)` — kalitga mos qiymatni qaytaradi, kalit yo'q bo'lsa `-1`.
- `remove(key)` — kalit bo'lsa, juftlikni o'chiradi.

Cheklovlar: `0 <= key, value <= 10^6`, ko'pi bilan `10^4` ta chaqiruv.

## Input/Output formati

```text
operations = ["MyHashMap", "put",  "put",  "get", "get", "put",  "get", "remove", "get"]
arguments  = [[],          [1, 1], [2, 2], [1],   [3],   [2, 1], [2],   [2],      [2]]
output     = [null,        null,   null,   1,     -1,    null,   1,     null,     -1]
```

### Qadam-baqadam tahlil

| # | Chaqiruv | Natija | Izoh |
|---|----------|--------|------|
| 0 | `MyHashMap()` | `null` | 1009 ta bo'sh bucket |
| 1 | `put(1, 1)` | `null` | bucket `1` ga `[1, 1]` |
| 2 | `put(2, 2)` | `null` | bucket `2` ga `[2, 2]` |
| 3 | `get(1)` | `1` | bucket `1` da topildi |
| 4 | `get(3)` | `-1` | bucket `3` bo'sh |
| 5 | `put(2, 1)` | `null` | kalit bor, qiymat `2 → 1` yangilandi |
| 6 | `get(2)` | `1` | yangilangan qiymat |
| 7 | `remove(2)` | `null` | `[2, 1]` o'chirildi |
| 8 | `get(2)` | `-1` | endi yo'q |

## G'oya: separate chaining

1. **Hash funksiya:** `key % 1009` kalitni bucket indeksiga aylantiradi.
2. **Bucket:** har bir bucket — `[key, value]` juftliklar ro'yxati (zanjir).
3. Turli kalitlar bitta bucketga tushishi mumkin (**kolliziya**). Shuning uchun bucket ichida kalit bo'yicha chiziqli qidiramiz.

## Yechim

```python
class MyHashMap:
    def __init__(self) -> None:
        self._size = 1009
        self._buckets = [[] for _ in range(self._size)]

    def _bucket(self, key: int) -> list:
        return self._buckets[key % self._size]

    def put(self, key: int, value: int) -> None:
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        for pair in self._bucket(key):
            if pair[0] == key:
                return pair[1]
        return -1

    def remove(self, key: int) -> None:
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return
```

### Dizayn qarorlari

- **Tub son (1009) bucket soni sifatida.** Kalitlar qandaydir qonuniyatga ega bo'lsa (masalan, hammasi 10 ga karrali), juft yoki "chiroyli" o'lcham ko'p kolliziya beradi. Tub son kalitlarni tekisroq taqsimlaydi.
- **Juftlik — `[key, value]` list.** `put` mavjud kalit uchun yangi juftlik yaratmasdan qiymatni joyida yangilaydi, shuning uchun bir kalit faqat bir marta saqlanadi.
- **`_bucket` yordamchi metodi.** Hash hisobi bitta joyda, uch operatsiya ham shuni ishlatadi.
- **`remove` ichida `return`.** `bucket.remove(pair)` iteratsiya paytida ro'yxatni o'zgartiradi, lekin darhol `return` qilinadi, shuning uchun xavfsiz.
- **Inkapsulyatsiya va `__slots__`.** Ichki holat `_private`, tashqaridan faqat 3 ta metod.

### HashSet (705) bilan taqqoslash

| | HashSet (705) | HashMap (706) |
|--|---------------|---------------|
| Saqlanadi | faqat kalit | `[key, value]` juftlik |
| Mavjud kalit bilan qo'shish | hech narsa qilmaydi | qiymatni yangilaydi |
| Yo'q kalit uchun o'qish | `contains → false` | `get → -1` |

## Murakkablik

n — elementlar soni, m — bucketlar soni (1009).

| Operatsiya | Time (o'rtacha) | Time (eng yomoni) | Space |
|-----------|------|------|-------|
| `__init__` | O(m) | O(m) | O(m) |
| `put` | O(n / m) ≈ O(1) | O(n) | O(1) |
| `get` | O(n / m) ≈ O(1) | O(n) | O(1) |
| `remove` | O(n / m) ≈ O(1) | O(n) | O(1) |

Umumiy xotira: O(n + m). Bucketlar soni qat'iy bo'lgani uchun `n` m dan ancha oshsa, zanjirlar uzayadi. Bu masalada `n ≤ 10^4` bo'lgani uchun zanjir o'rtacha ~10 ta element, ya'ni amalda O(1).

## Muhim xulosalar

- Hash jadval = **hash funksiya + kolliziyani hal qilish** (bu yerda chaining).
- Bucket soni qat'iy bo'lsa, o'rtacha O(1) faqat `n` ning m ga nisbati kichik bo'lganda to'g'ri. Real HashMap'lar load factor oshganda **rehash** qiladi.
- Mavjud kalitni yangilashni unutmaslik kerak: aks holda bir kalit ikki marta saqlanib qoladi.

## Ishga tushirish

```bash
python solution.py
# 706 Design HashMap: all checks passed
```

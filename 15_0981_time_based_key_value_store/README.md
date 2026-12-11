# 981. Time Based Key-Value Store

![Medium](https://img.shields.io/badge/Difficulty-Medium-f59e0b) ![Binary Search](https://img.shields.io/badge/Topic-Hash%20Map%20%2B%20Binary%20Search-3b82f6) ![O(log n)](https://img.shields.io/badge/get-O(log%20n)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/time-based-key-value-store/) · 📄 [solution.py](solution.py)

## Masala

Har bir kalitning **barcha versiyalarini** saqlaydigan key-value store yozing:

- `TimeMap()` — bo'sh store.
- `set(key, value, timestamp)` — `key` uchun `timestamp` vaqtida `value` ni saqlaydi.
- `get(key, timestamp)` — `timestamp_prev <= timestamp` shartini qanoatlantiradigan **eng katta** `timestamp_prev` dagi qiymatni qaytaradi. Bunday versiya bo'lmasa, `""`.

Cheklovlar: `1 <= timestamp <= 10^7`, **`set` dagi barcha timestamp'lar qat'iy o'sib boradi**, jami ko'pi bilan `2 * 10^5` ta chaqiruv.

Real hayotdagi o'xshashi: **versiyalangan konfiguratsiya**, narxlar tarixi ("kecha soat 15:00 da narx qancha edi?"), ma'lumotlar bazalaridagi MVCC.

## Input/Output formati

```text
operations = ["TimeMap", "set",              "get",      "get",      "set",               "get",      "get"]
arguments  = [[],        ["foo", "bar", 1],  ["foo", 1], ["foo", 3], ["foo", "bar2", 4],  ["foo", 4], ["foo", 5]]
output     = [null,      null,               "bar",      "bar",      null,                "bar2",     "bar2"]
```

### Qadam-baqadam tahlil

| Chaqiruv | `foo` tarixi `(vaqt, qiymat)` | `bisect_right` | Natija |
|----------|-------------------------------|----------------|--------|
| `set("foo", "bar", 1)` | `[(1, bar)]` | — | `null` |
| `get("foo", 1)` | `[(1, bar)]` | `[1]` da `1` → indeks 1 | `bar` (indeks 0) |
| `get("foo", 3)` | `[(1, bar)]` | `3` → indeks 1 | `bar` (1 ≤ 3 dagi eng so'nggisi) |
| `set("foo", "bar2", 4)` | `[(1, bar), (4, bar2)]` | — | `null` |
| `get("foo", 4)` | — | `[1, 4]` da `4` → indeks 2 | `bar2` |
| `get("foo", 5)` | — | `5` → indeks 2 | `bar2` |

## G'oya: hash map + binary search

1. **Hash map** kalit bo'yicha uning tarixini O(1) da topadi.
2. Timestamp'lar o'sib borgani uchun har bir kalitning tarixi **allaqachon saralangan**: `set` faqat oxiriga qo'shadi, saralash kerak emas.
3. `get` da `bisect_right(times, timestamp)` so'ralgan vaqtdan **keyingi** birinchi versiya indeksini beradi. Javob undan bitta oldingi element.

```python
def get(self, key: str, timestamp: int) -> str:
    times = self._times.get(key)
    if not times:
        return ""
    index = bisect_right(times, timestamp)
    if index == 0:
        return ""            # hamma versiya so'ralgan vaqtdan keyin
    return self._values[key][index - 1]
```

### Nega `bisect_right`, `bisect_left` emas?

So'ralgan vaqtda aynan versiya bo'lsa, u ham **kirishi** kerak (`<=`):

- `bisect_right([1, 4], 4)` → `2` → indeks `1` → `bar2` ✅
- `bisect_left([1, 4], 4)` → `1` → indeks `0` → `bar` ❌

## OOP dizayn qarorlari

- **Ikkita parallel ro'yxat** (`_times`, `_values`), `(timestamp, value)` juftliklari ro'yxati emas. `bisect` to'g'ridan-to'g'ri butun sonlar ustida ishlaydi: tuple solishtirish ham, `key=` funksiyasi ham kerak emas.
- **Invariantni himoya qilish.** Binary search faqat saralangan ro'yxatda to'g'ri ishlaydi. LeetCode tartibni kafolatlaydi, lekin real tizimda kechikkan yozuv kelishi mumkin. Shuning uchun tartibsiz `timestamp` uchun `ValueError` ko'tariladi, natija jim buzilmaydi.
- **Bo'sh qiymat `""`**, `None` emas: bu API kontraktida belgilangan.
- **`__slots__`** va yashirin `_times`/`_values` ichki tuzilmani tashqaridan o'zgartirishdan saqlaydi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `set` | O(1) amortized | O(1) har bir versiyaga |
| `get` | O(log n) | O(1) |
| Umumiy | — | O(barcha `set` chaqiruvlari) |

`n` — shu kalitning versiyalari soni.

## Muqobil yondashuvlar

| Usul | `set` | `get` | Izoh |
|------|-------|-------|------|
| Har bir kalitga ro'yxat + chiziqli qidiruv | O(1) | O(n) | Versiyalar ko'p bo'lsa sekin |
| `dict[(key, timestamp)]` | O(1) | O(t) | Vaqt bo'yicha orqaga yurish kerak |
| **Ro'yxat + `bisect`** | **O(1)** | **O(log n)** | Tartibli qo'shilish tufayli optimal |
| Balanced tree / SortedList | O(log n) | O(log n) | Timestamp'lar tartibsiz kelganda kerak |

## Muhim xulosalar

- Ma'lumot **tartib bilan** kelsa, saralangan tuzilma bepul hosil bo'ladi. Undan binary search uchun foydalaning.
- "≤ X bo'lgan eng katta element" savoli `bisect_right(...) - 1` bilan yechiladi.
- Algoritmning taxminlarini (bu yerda "timestamp o'sib boradi") kodda tekshirib qo'yish tizimni ishonchli qiladi.

## Ishga tushirish

```bash
python solution.py
# 981 Time Based Key-Value Store: all checks passed
```

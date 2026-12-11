# 933. Number of Recent Calls

![Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e) ![Queue](https://img.shields.io/badge/Topic-Queue%20%2F%20Sliding%20Window-3b82f6) ![O(1)](https://img.shields.io/badge/ping-O(1)%20amortized-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/number-of-recent-calls/) · 📄 [solution.py](solution.py)

## Masala

So'rovlarni sanovchi `RecentCounter` klassini yozing:

- `RecentCounter()` — so'rovlar yo'q holatda boshlaydi.
- `ping(t)` — `t` millisekundda yangi so'rov qo'shadi va **`[t - 3000, t]`** oralig'idagi (ikkala chegara ham kiradi) so'rovlar sonini qaytaradi.

Cheklovlar: `1 <= t <= 10^9`, har bir `ping` oldingisidan **qat'iy katta** `t` bilan chaqiriladi, ko'pi bilan `10^4` ta chaqiruv.

Backend'dagi o'xshashi: **rate limiter** ("oxirgi 3 soniyada nechta so'rov keldi?").

## Input/Output formati

```text
operations = ["RecentCounter", "ping", "ping", "ping", "ping"]
arguments  = [[],              [1],    [100],  [3001], [3002]]
output     = [null,            1,      2,      3,      3]
```

### Qadam-baqadam tahlil

| Chaqiruv | Oyna `[t-3000, t]` | Olib tashlanganlar | Queue | Natija |
|----------|--------------------|--------------------|-------|--------|
| `ping(1)` | `[-2999, 1]` | — | `[1]` | `1` |
| `ping(100)` | `[-2900, 100]` | — | `[1, 100]` | `2` |
| `ping(3001)` | `[1, 3001]` | — (1 chegarada, kiradi) | `[1, 100, 3001]` | `3` |
| `ping(3002)` | `[2, 3002]` | `1` | `[100, 3001, 3002]` | `3` |

## G'oya: sliding window + queue

`t` faqat o'sgani uchun **eng eski vaqt doim queue boshida** turadi. Har bir `ping` da:

1. `t` ni queue oxiriga qo'shamiz.
2. Boshidagi `t - 3000` dan kichik vaqtlarni olib tashlaymiz.
3. Qolgan elementlar aynan oynadagi so'rovlar, javob esa `len(queue)`.

```python
def ping(self, t: int) -> int:
    self._window.append(t)
    oldest_allowed = t - self.WINDOW_MS
    while self._window[0] < oldest_allowed:
        self._window.popleft()
    return len(self._window)
```

## OOP dizayn qarorlari

- **`deque` va `list`.** `list.pop(0)` hamma elementni siljitadi, ya'ni O(n). `deque.popleft()` esa O(1).
- **`WINDOW_MS` konstantasi.** 3000 "magic number" emas, nomlangan klass atributi. Oynani o'zgartirish uchun bitta qatorni almashtirish yetadi.
- **Kirishni tekshirish.** LeetCode `t` o'sib borishini kafolatlaydi, lekin real tizimda vaqt orqaga ketishi mumkin. Unda sanoq jim buzilmasligi uchun `ValueError` ko'tariladi.
- **`__slots__`** va yashirin `_window` holatni tashqaridan o'zgartirishdan himoya qiladi.
- **`while` bo'sh queue'da xavfsiz.** `t` yangi qo'shilgani uchun queue hech qachon bo'sh bo'lmaydi va `t >= t - 3000`, shuning uchun sikl `t` ning o'zida to'xtaydi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `ping` | O(1) amortized | — |
| Umumiy | — | O(W), W ≤ 3001 |

**Amortizatsiya:** bitta `ping` ko'p elementni olib tashlashi mumkin. Lekin har bir vaqt queue'ga **bir marta** kiradi va **ko'pi bilan bir marta** chiqadi, shuning uchun `n` ta chaqiruvning umumiy ishi O(n), bittasiga o'rtacha O(1).

**Xotira:** vaqtlar qat'iy o'suvchi butun sonlar bo'lgani uchun 3000 ms oynaga ko'pi bilan 3001 ta vaqt sig'adi.

## Muqobil: binary search

Barcha vaqtlarni ro'yxatda saqlab, `bisect_left(times, t - 3000)` bilan oyna boshini topish mumkin. U O(log n) ishlaydi, lekin eski vaqtlar o'chmagani uchun xotira cheksiz o'sadi. Queue yechimi esa faqat kerakli oynani saqlaydi.

## Muhim xulosalar

- Ma'lumot **tartib bilan** kelsa (bu yerda vaqt), keraksiz qismni boshidan kesish oddiy queue bilan amalga oshadi.
- Amortizatsiyalangan tahlilni "har bir element necha marta kiradi va chiqadi" savoli bilan qilish oson.
- Bu yechim rate limiting'dagi **sliding window log** algoritmining soddalashtirilgan ko'rinishi.

## Ishga tushirish

```bash
python solution.py
# 933 Number of Recent Calls: all checks passed
```

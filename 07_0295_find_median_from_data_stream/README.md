# 295. Find Median from Data Stream

![Hard](https://img.shields.io/badge/Difficulty-Hard-ef4444) ![Heap](https://img.shields.io/badge/Topic-Two%20Heaps-3b82f6) ![O(log n)](https://img.shields.io/badge/Time-O(log%20n)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/find-median-from-data-stream/) · 📄 [solution.py](solution.py)

## Masala

Sonlar oqim (stream) bo'lib keladi. Istalgan paytda shu vaqtgacha kelgan sonlarning **medianasini** topish kerak.

- `MedianFinder()` — bo'sh obyekt yaratadi.
- `addNum(num)` — oqimga son qo'shadi.
- `findMedian()` — medianani qaytaradi. Elementlar soni juft bo'lsa, o'rtadagi ikkitasining o'rtacha qiymati.

Cheklovlar: `-10^5 <= num <= 10^5`, `findMedian` chaqirilganda kamida bitta element bor, ko'pi bilan `5 * 10^4` ta chaqiruv.

## Input/Output formati

```text
operations = ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
arguments  = [[],             [1],      [2],      [],           [3],      []]
output     = [null,           null,     null,     1.5,          null,     2.0]
```

## Nega oddiy yechim yetarli emas?

| Yondashuv | `addNum` | `findMedian` |
|-----------|----------|--------------|
| Har safar saralash | O(1) | O(n log n) |
| Saralangan listga qo'shish (`bisect.insort`) | O(n) | O(1) |
| **Ikki heap** | **O(log n)** | **O(1)** |

Medianani topish uchun butun ro'yxat saralangan bo'lishi shart emas, faqat **o'rtadagi chegara** kerak.

## G'oya: ikki heap

- `low` — kichik yarmi, **max-heap** (Python'da qiymatlar manfiy qilib saqlanadi).
- `high` — katta yarmi, **min-heap**.

Invariantlar (har `addNum`dan keyin):
1. `low` dagi har bir element ≤ `high` dagi har bir element.
2. `len(low) == len(high)` yoki `len(low) == len(high) + 1`.

Shunda mediana doim heap tepalarida bo'ladi.

### Qadam-baqadam tahlil

| Chaqiruv | `low` (haqiqiy qiymatlar) | `high` | Mediana |
|----------|-------|--------|---------|
| `addNum(1)` | `{1}` | `{}` | `1.0` |
| `addNum(2)` | `{1}` | `{2}` | `1.5` |
| `addNum(3)` | `{1, 2}` | `{3}` | `2.0` |

## Yechim

```python
from heapq import heappush, heappushpop


class MedianFinder:
    def __init__(self) -> None:
        self._low: list[int] = []   # max-heap (manfiy qiymatlar)
        self._high: list[int] = []  # min-heap

    def addNum(self, num: int) -> None:
        if len(self._low) == len(self._high):
            heappush(self._low, -heappushpop(self._high, num))
        else:
            heappush(self._high, -heappushpop(self._low, -num))

    def findMedian(self) -> float:
        if len(self._low) > len(self._high):
            return float(-self._low[0])
        return (-self._low[0] + self._high[0]) / 2
```

### Dizayn qarorlari

- **Elementni "qarshi" heap orqali o'tkazish.** `low` o'sishi kerak bo'lsa, `num` avval `high`ga kiradi va undan eng kichigi `low`ga ko'chadi. Natijada ikkala invariant ham alohida `if`larsiz saqlanadi.
- **`heappushpop`** alohida `push` + `pop`dan tezroq va qisqaroq.
- **Max-heap uchun manfiy qiymat.** `heapq` faqat min-heap beradi.
- **Qo'shimcha element doim `low`da.** Toq sondagi elementlarda mediana bitta joydan olinadi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `addNum` | O(log n) | O(1) |
| `findMedian` | O(1) | O(1) |

Umumiy xotira: O(n).

## Follow-up savollar

- **Barcha sonlar `[0, 100]` oralig'ida bo'lsa?** 101 ta hisoblagichli massiv: `addNum` O(1), `findMedian` O(101) = O(1).
- **99% sonlar shu oraliqda bo'lsa?** O'sha oraliq uchun hisoblagichlar, tashqaridagilar uchun "pastda" va "yuqorida" sanoqlari (kerak bo'lsa alohida saralangan tuzilmalar).

## Muhim xulosalar

- "Oqimdan mediana" yoki "k-chi element" masalalarida **ikki heap** shablonini eslang.
- Avval invariantlarni yozing, keyin `addNum` ularni saqlashini ta'minlang.

## Ishga tushirish

```bash
python solution.py
# 295 Find Median from Data Stream: all checks passed
```

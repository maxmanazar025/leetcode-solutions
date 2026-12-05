# 895. Maximum Frequency Stack

![Hard](https://img.shields.io/badge/Difficulty-Hard-ef4444) ![Stack](https://img.shields.io/badge/Topic-Stack%20%2F%20Hash%20Map-3b82f6) ![O(1)](https://img.shields.io/badge/Time-O(1)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/maximum-frequency-stack/) · 📄 [solution.py](solution.py)

## Masala

Maxsus stack yarating:

- `FreqStack()` — bo'sh stack.
- `push(val)` — tepaga qiymat qo'shadi.
- `pop()` — **eng ko'p uchraydigan** qiymatni olib tashlaydi va qaytaradi. Bir nechtasi teng bo'lsa, tepaga **eng yaqini** olinadi.

Cheklovlar: `0 <= val <= 10^9`, ko'pi bilan `2 * 10^4` ta chaqiruv, `pop` faqat bo'sh bo'lmagan stackda chaqiriladi.

## Input/Output formati

```text
operations = ["FreqStack", "push", "push", "push", "push", "push", "push", "pop", "pop", "pop", "pop"]
arguments  = [[],          [5],    [7],    [5],    [7],    [4],    [5],    [],    [],    [],    []]
output     = [null,        null,   null,   null,   null,   null,   null,   5,     7,     5,     4]
```

## G'oya: har bir chastotaga alohida stack

- `freq[v]` — `v` hozir necha marta bor.
- `groups[f]` — chastotasi `f` ga yetgan qiymatlar stacki (kelish tartibida).
- `max_freq` — eng katta bo'sh bo'lmagan guruh.

Muhim nuqta: 3 marta kelgan qiymat `groups[1]`, `groups[2]` va `groups[3]` ning **har birida** turadi. Shuning uchun `groups[3]` dan olinsa, eski o'rinlari saqlanib qoladi.

### Qadam-baqadam tahlil

`push` 5, 7, 5, 7, 4, 5 dan keyin:

```text
groups[1] = [5, 7, 4]
groups[2] = [5, 7]
groups[3] = [5]          max_freq = 3
```

| # | `pop` natijasi | Qaysi guruhdan | Keyingi `max_freq` |
|---|----------------|----------------|--------------------|
| 1 | `5` | `groups[3]` | 2 |
| 2 | `7` | `groups[2]` | 2 |
| 3 | `5` | `groups[2]` | 1 |
| 4 | `4` | `groups[1]` | 1 |

## Yechim

```python
class FreqStack:
    def __init__(self) -> None:
        self._freq: dict[int, int] = {}
        self._groups: dict[int, list[int]] = {}
        self._max_freq = 0

    def push(self, val: int) -> None:
        f = self._freq.get(val, 0) + 1
        self._freq[val] = f
        self._groups.setdefault(f, []).append(val)
        self._max_freq = max(self._max_freq, f)

    def pop(self) -> int:
        group = self._groups[self._max_freq]
        val = group.pop()
        self._freq[val] -= 1
        if not group:
            del self._groups[self._max_freq]
            self._max_freq -= 1
        return val
```

### Nega `max_freq -= 1` yetarli?

`f` chastotaga yetgan har bir qiymat oldin `f - 1` guruhiga ham qo'shilgan. Demak, `groups[f]` bo'shasa va stackda element qolgan bo'lsa, `groups[f - 1]` albatta bo'sh emas. Maksimumni qidirish shart emas.

### Nega heap emas?

`(chastota, tartib raqami, qiymat)` bilan max-heap ham ishlaydi, lekin har amal O(log n). Guruhlangan stacklar O(1) beradi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `push` | O(1) | O(1) |
| `pop` | O(1) | O(1) |

Umumiy xotira: O(n).

## Muhim xulosalar

- Ikki mezon (chastota, keyin yangilik) bo'lsa, birinchisi bo'yicha **guruhlang**, ikkinchisini guruh ichidagi stack tartibi o'zi hal qiladi.
- Bu g'oya [460. LFU Cache](../04_0460_lfu_cache/) dagi frequency buckets bilan qarindosh.

## Ishga tushirish

```bash
python solution.py
# 895 Maximum Frequency Stack: all checks passed
```

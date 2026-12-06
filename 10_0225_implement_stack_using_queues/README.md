# 225. Implement Stack using Queues

![Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e) ![Queue](https://img.shields.io/badge/Topic-Stack%20%2F%20Queue-3b82f6) ![O(n)](https://img.shields.io/badge/push-O(n)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/implement-stack-using-queues/) · 📄 [solution.py](solution.py)

## Masala

Faqat **queue** amallaridan (oxiriga qo'shish, boshidan olish, boshini ko'rish, hajm, bo'shligini tekshirish) foydalanib **LIFO stack** yarating.

- `MyStack()` — bo'sh stack.
- `push(x)` — `x` ni tepaga qo'shadi.
- `pop()` — tepadagi elementni olib tashlaydi va qaytaradi.
- `top()` — tepadagi elementni qaytaradi.
- `empty()` — stack bo'sh bo'lsa `true`.

Cheklovlar: `1 <= x <= 9`, ko'pi bilan 100 ta chaqiruv, `pop` va `top` faqat bo'sh bo'lmagan stackda chaqiriladi.

Bu masala [232. Implement Queue using Stacks](../05_0232_implement_queue_using_stacks/) ning teskarisi.

## Input/Output formati

```text
operations = ["MyStack", "push", "push", "top", "pop", "empty"]
arguments  = [[],        [1],    [2],    [],    [],    []]
output     = [null,      null,   null,   2,     2,     false]
```

## G'oya: push paytida aylantirish

Queue'da boshidagi element birinchi chiqadi. Stack uchun esa **eng oxirgi qo'shilgan** element boshida turishi kerak. Shuning uchun yangi element qo'shilgach, eskilarini uning orqasiga o'tkazamiz:

1. Yangi elementni oxiriga qo'shamiz.
2. Undan oldingi `n` ta elementni birma-bir boshidan olib, oxiriga qo'shamiz.

### Qadam-baqadam tahlil

Queue'ning chap tomoni — boshi (stack tepasi).

| Chaqiruv | Qo'shgandan keyin | Aylantirgandan keyin | Natija |
|----------|-------------------|----------------------|--------|
| `push(1)` | `[1]` | `[1]` | `null` |
| `push(2)` | `[1, 2]` | `[2, 1]` (1 ta aylantirildi) | `null` |
| `top()` | `[2, 1]` | — | `2` |
| `pop()` | `[1]` | — | `2` |
| `empty()` | `[1]` | — | `false` |

## Yechim

```python
from collections import deque


class MyStack:
    def __init__(self) -> None:
        self._queue: deque[int] = deque()

    def push(self, x: int) -> None:
        self._queue.append(x)
        for _ in range(len(self._queue) - 1):
            self._queue.append(self._queue.popleft())

    def pop(self) -> int:
        return self._queue.popleft()

    def top(self) -> int:
        return self._queue[0]

    def empty(self) -> bool:
        return not self._queue
```

### Dizayn qarorlari

- **Bitta queue.** Ikkita queue ham ishlaydi, lekin ortiqcha: bitta queue va aylantirish yetarli, xotira va kod kam.
- **Murakkablik `push`ga ko'chirilgan.** Shunda `pop`, `top` va `empty` O(1) bo'ladi. Stack'da odatda ular tez-tez chaqiriladi.
- **`deque`.** `list.pop(0)` O(n), `deque.popleft()` O(1). Faqat queue amallari ishlatilgan (`append`, `popleft`, `[0]`, `len`).

### 232 bilan taqqoslash

| | 232: queue stack'lardan | 225: stack queue'dan |
|--|------------------------|----------------------|
| Tuzilma | ikkita stack | bitta queue |
| Og'ir amal | `pop` / `peek` (amortizatsiyalangan O(1)) | `push` O(n) |
| Amortizatsiya | ha | yo'q: har `push` O(n) |

Stack'dan navbat yasaganda teskari tartib ikki marta qo'llanib, amortizatsiya imkonini beradi. Queue'dan stack yasaganda esa tartibni har safar qayta tiklash kerak.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `push` | O(n) | O(1) |
| `pop` | O(1) | O(1) |
| `top` | O(1) | O(1) |
| `empty` | O(1) | O(1) |

Umumiy xotira: O(n).

## Muhim xulosalar

- Tartibni o'zgartirish kerak bo'lsa, qimmat amalni qaysi operatsiyaga berishni **o'zingiz tanlaysiz**.
- Follow-up: `push` ni O(1) qilib, `pop` ni O(n) qilsa ham bo'ladi. Ikkalasini ham O(1) qilib bo'lmaydi.

## Ishga tushirish

```bash
python solution.py
# 225 Implement Stack using Queues: all checks passed
```

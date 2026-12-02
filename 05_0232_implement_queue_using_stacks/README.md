# 232. Implement Queue using Stacks

![Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e) ![Stack](https://img.shields.io/badge/Topic-Stack%20%2F%20Queue-3b82f6) ![O(1)](https://img.shields.io/badge/Time-O(1)%20amortized-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/implement-queue-using-stacks/) · 📄 [solution.py](solution.py)

## Masala

Faqat **stack** amallaridan (tepaga qo'shish, tepadan olish, tepani ko'rish, hajm, bo'shligini tekshirish) foydalanib **FIFO navbat** (queue) yarating.

- `MyQueue()` — bo'sh navbat yaratadi.
- `push(x)` — `x` ni navbat oxiriga qo'shadi.
- `pop()` — navbat boshidagi elementni olib tashlaydi va qaytaradi.
- `peek()` — navbat boshidagi elementni olib tashlamasdan qaytaradi.
- `empty()` — navbat bo'sh bo'lsa `true`, aks holda `false`.

Cheklovlar: `1 <= x <= 9`, jami ko'pi bilan 100 ta chaqiruv, `pop` va `peek` faqat bo'sh bo'lmagan navbatda chaqiriladi.

## Input/Output formati

```text
operations = ["MyQueue", "push", "push", "peek", "pop", "empty"]
arguments  = [[],        [1],    [2],    [],     [],    []]
output     = [null,      null,   null,   1,      1,     false]
```

### Qadam-baqadam tahlil

| # | Chaqiruv | `first_in` | `first_out` | Natija |
|---|----------|-----------|-------------|--------|
| 0 | `MyQueue()` | `[]` | `[]` | `null` |
| 1 | `push(1)` | `[1]` | `[]` | `null` |
| 2 | `push(2)` | `[1, 2]` | `[]` | `null` |
| 3 | `peek()` | `[]` | `[2, 1]` — ko'chirildi | `1` |
| 4 | `pop()` | `[]` | `[2]` | `1` |
| 5 | `empty()` | `[]` | `[2]` | `false` |

## G'oya: ikkita stack

Stack — LIFO, navbat — FIFO. Elementlarni bitta stackdan boshqasiga ko'chirsak, tartib **teskari** bo'ladi. Ikki marta teskari qilingan tartib esa asl (FIFO) tartibdir.

- `first_in` — kiruvchi stack. Har bir `push` shu yerga tushadi.
- `first_out` — chiquvchi stack. Uning tepasi — navbatning boshi.
- Ko'chirish **faqat `first_out` bo'sh bo'lganda** bajariladi. Bo'sh bo'lmasa, uning tepasi allaqachon to'g'ri element.

## Yechim

```python
class MyQueue:
    def __init__(self) -> None:
        self._first_in: list[int] = []
        self._first_out: list[int] = []

    def _move_if_needed(self) -> None:
        if not self._first_out:
            while self._first_in:
                self._first_out.append(self._first_in.pop())

    def push(self, x: int) -> None:
        self._first_in.append(x)

    def pop(self) -> int:
        self._move_if_needed()
        return self._first_out.pop()

    def peek(self) -> int:
        self._move_if_needed()
        return self._first_out[-1]

    def empty(self) -> bool:
        return not self._first_in and not self._first_out
```

### Dizayn qarorlari

- **Lazy ko'chirish.** Har `pop`da hammasini ko'chirmaymiz, faqat `first_out` tugaganda. Shu sababli har bir element eng ko'pi bilan **bir marta** ko'chiriladi.
- **`_move_if_needed` yordamchi metodi.** `pop` va `peek` bir xil mantiqqa tayanadi, takrorlanish yo'q.
- **Ko'chirishni `push`da qilmaslik.** Agar `push` har safar ko'chirsa, u O(n) bo'lib qoladi. Bizda `push` har doim O(1).
- **Inkapsulyatsiya va `__slots__`.** Ichki stacklar `_private`, tashqaridan faqat 4 ta metod orqali o'zgaradi.

### Nega amortizatsiyalangan O(1)?

Bitta `pop` ko'chirish tufayli O(n) bo'lishi mumkin. Lekin har bir element hayoti davomida:
1. bir marta `first_in` ga `push` qilinadi,
2. bir marta `first_out` ga ko'chiriladi,
3. bir marta `first_out` dan `pop` qilinadi.

Jami 3 ta amal, ya'ni n ta element uchun O(n) ish. n ta operatsiyaga bo'lsak, o'rtacha **O(1)**.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `push` | O(1) | O(1) |
| `pop` | O(1) amortized (eng yomoni O(n)) | O(1) |
| `peek` | O(1) amortized (eng yomoni O(n)) | O(1) |
| `empty` | O(1) | O(1) |

Umumiy xotira: O(n) — n ta element ikki stackda jami bir marta saqlanadi.

## Muhim xulosalar

- Ikki marta teskari qilish tartibni tiklaydi: shu tufayli stackdan navbat yasash mumkin.
- Ko'chirishni **kechiktiring** (lazy) va faqat chiqish stacki bo'sh bo'lganda bajaring.
- "O(1)" va "amortizatsiyalangan O(1)" farqini intervyuda aniq ayting.

## Ishga tushirish

```bash
python solution.py
# 232 Implement Queue using Stacks: all checks passed
```

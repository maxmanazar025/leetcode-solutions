# 155. Min Stack

![Medium](https://img.shields.io/badge/Difficulty-Medium-f59e0b) ![Stack](https://img.shields.io/badge/Topic-Stack%20%2F%20Design-3b82f6) ![O(1)](https://img.shields.io/badge/Time-O(1)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/min-stack/) · 📄 [solution.py](solution.py)

## Masala

Oddiy stack amallariga qo'shimcha ravishda **minimal elementni O(1) da** qaytaradigan stack yarating.

- `MinStack()` — bo'sh stack.
- `push(val)` — tepaga qo'shadi.
- `pop()` — tepadagi elementni olib tashlaydi.
- `top()` — tepadagi elementni qaytaradi.
- `getMin()` — stackdagi eng kichik elementni qaytaradi.

Cheklovlar: `-2^31 <= val <= 2^31 - 1`, `pop`, `top`, `getMin` faqat bo'sh bo'lmagan stackda chaqiriladi, ko'pi bilan `3 * 10^4` ta chaqiruv.

## Input/Output formati

```text
operations = ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"]
arguments  = [[],         [-2],   [0],    [-3],   [],       [],    [],    []]
output     = [null,       null,   null,   null,   -3,       null,  0,     -2]
```

Diqqat: `pop()` hech narsa qaytarmaydi, shuning uchun natijada `null`.

## Nega oddiy yechim yetarli emas?

`min(stack)` har safar O(n). Bitta `min` o'zgaruvchisi saqlasak, **minimal element pop qilinganda** keyingi minimalni bilmaymiz.

## G'oya: har bir elementning yonida joriy minimum

Har bir stack elementi `(qiymat, shu elementgacha bo'lgan minimum)` juftligi bo'ladi. Yangi element qo'shilganda:

```text
yangi minimum = min(yangi qiymat, oldingi elementning minimumi)
```

Element olib tashlansa, uning minimumi ham birga ketadi, qolganlarniki esa o'z holicha turadi.

### Qadam-baqadam tahlil

| Chaqiruv | Stack (qiymat, min), tepa o'ngda | Natija |
|----------|-------|--------|
| `push(-2)` | `(-2,-2)` | `null` |
| `push(0)` | `(-2,-2) (0,-2)` | `null` |
| `push(-3)` | `(-2,-2) (0,-2) (-3,-3)` | `null` |
| `getMin()` | — | `-3` |
| `pop()` | `(-2,-2) (0,-2)` | `null` |
| `top()` | — | `0` |
| `getMin()` | — | `-2` |

## Yechim

```python
class MinStack:
    def __init__(self) -> None:
        self._stack: list[tuple[int, int]] = []  # (value, min so far)

    def push(self, val: int) -> None:
        current_min = min(val, self._stack[-1][1]) if self._stack else val
        self._stack.append((val, current_min))

    def pop(self) -> None:
        self._stack.pop()

    def top(self) -> int:
        return self._stack[-1][0]

    def getMin(self) -> int:
        return self._stack[-1][1]
```

### Dizayn qarorlari

- **Bitta stack, juftliklar bilan.** Ikkita parallel stack (asosiy va minimumlar) ham ishlaydi, lekin ikkalasini sinxron saqlash kerak. Bitta stack bunday xatoni yo'q qiladi.
- **Invariant:** `stack[i][1] == min(stack[0..i] qiymatlari)`. `push` buni saqlaydi, `pop` buzmaydi.
- **Takroriy minimum muammosi hal bo'lgan.** Minimum ikki marta qo'shilsa, ikkinchisini pop qilgandan keyin ham birinchisining minimumi o'z joyida. Faqat "minimum o'zgarganda" alohida stackka yozadigan variantda `<` o'rniga `<=` ishlatmasa, shu yerda xato chiqadi.
- **Bo'sh stack `IndexError` beradi.** LeetCode bunday chaqiruv qilmaydi, lekin jim noto'g'ri natija qaytarmaydi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `push` | O(1) | O(1) |
| `pop` | O(1) | O(1) |
| `top` | O(1) | O(1) |
| `getMin` | O(1) | O(1) |

Umumiy xotira: O(n), har elementga bitta qo'shimcha son.

## Muhim xulosalar

- "O(1) da agregat (min/max)" kerak bo'lsa, agregatni **har bir holat bilan birga** saqlang.
- Stack'ning xossasi (faqat tepadan o'zgaradi) tufayli bu agregat hech qachon qayta hisoblanmaydi.

## Ishga tushirish

```bash
python solution.py
# 155 Min Stack: all checks passed
```

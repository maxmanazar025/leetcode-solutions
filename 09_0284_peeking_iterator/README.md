# 284. Peeking Iterator

![Medium](https://img.shields.io/badge/Difficulty-Medium-f59e0b) ![Abstraction](https://img.shields.io/badge/Topic-Abstraction%20%2F%20Iterator-3b82f6) ![O(1)](https://img.shields.io/badge/Time-O(1)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/peeking-iterator/) · 📄 [solution.py](solution.py)

## Masala

`next()` va `hasNext()` metodlari bor iterator berilgan. Unga `peek()` qo'shish kerak.

- `PeekingIterator(iterator)` — iteratorni o'rab oladi.
- `next()` — keyingi elementni qaytaradi va oldinga siljiydi.
- `peek()` — keyingi elementni qaytaradi, lekin **siljimaydi**.
- `hasNext()` — yana element bor bo'lsa `true`.

Cheklovlar: `1 <= nums.length <= 1000`, `1 <= nums[i] <= 1000`, `next` va `peek` faqat element qolganida chaqiriladi, ko'pi bilan 1000 ta chaqiruv.

## Input/Output formati

```text
operations = ["PeekingIterator", "next", "peek", "next", "next", "hasNext"]
arguments  = [[[1, 2, 3]],       [],     [],     [],     [],     []]
output     = [null,              1,      2,      2,      3,      false]
```

## Abstraction nima?

Abstraction — **nima qilinishini** (interfeys) **qanday qilinishidan** (implementatsiya) ajratish.

```text
Iterator (ABC)          ← faqat shartnoma: next(), hasNext()
├── ListIterator        ← aniq implementatsiya: list + index
└── PeekingIterator     ← istalgan Iterator ustiga peek() qo'shadi
```

`PeekingIterator` ortida list, fayl yoki tarmoq oqimi turganini bilmaydi. U faqat ikkita metodga tayanadi.

## G'oya: bitta elementli bufer

Iteratorni orqaga qaytarib bo'lmaydi. Shuning uchun `peek` elementni manbadan oladi va **buferda saqlab turadi**. Keyingi `next` shu buferni beradi.

### Qadam-baqadam tahlil (`[1, 2, 3]`)

| Chaqiruv | Natija | Bufer (keyin) | Manbada qolgan |
|----------|--------|---------------|----------------|
| `next()` | `1` | bo'sh | `2, 3` |
| `peek()` | `2` | `2` | `3` |
| `next()` | `2` | bo'sh | `3` |
| `next()` | `3` | bo'sh | — |
| `hasNext()` | `false` | bo'sh | — |

## Yechim

```python
class PeekingIterator:
    def __init__(self, iterator):
        self._source = iterator
        self._buffer = None
        self._has_buffer = False

    def peek(self):
        if not self._has_buffer:
            self._buffer = self._source.next()
            self._has_buffer = True
        return self._buffer

    def next(self):
        if not self._has_buffer:
            return self._source.next()
        item = self._buffer
        self._buffer = None
        self._has_buffer = False
        return item

    def hasNext(self):
        return self._has_buffer or self._source.hasNext()
```

`Iterator` abstract klassi va `ListIterator` [solution.py](solution.py) da. LeetCode'da `Iterator` tayyor beriladi, shuning uchun u yerga faqat `PeekingIterator` yuboriladi.

### Dizayn qarorlari

- **`ABC` va `@abstractmethod`.** Shartnoma kod darajasida majburiy: `Iterator()` ni yaratib bo'lmaydi, metodni unutgan voris klass ham yaratilmaydi.
- **Interfeysga bog'lanish.** `PeekingIterator` `ListIterator`ga emas, `Iterator`ga tayanadi (Dependency Inversion).
- **O'zi ham `Iterator`.** Uni iterator kutilgan istalgan joyga berish mumkin (Decorator pattern).
- **Alohida `_has_buffer` flag.** `None` ni "bufer bo'sh" belgisi qilsak, qiymati `None` bo'lgan element yo'qolib qoladi.
- **Lazy o'qish.** `peek` chaqirilmaguncha manbadan oldindan hech narsa olinmaydi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `peek` | O(1) | O(1) |
| `next` | O(1) | O(1) |
| `hasNext` | O(1) | O(1) |

Manba iteratorining amallari O(1) deb olingan. Butun ro'yxatni nusxalash kerak emas.

## Follow-up: boshqa tiplar bilan ishlashi

Klass `Generic[T]` qilib yozilgan, shuning uchun faqat butun son emas, istalgan tip bilan ishlaydi.

## Muhim xulosalar

- Abstraction tufayli kod **implementatsiyani bilmasdan** unga yangi imkoniyat qo'sha oladi.
- Butun ma'lumotni listga yig'ish ham ishlaydi, lekin O(n) xotira oladi va cheksiz oqimda ishlamaydi.

## Ishga tushirish

```bash
python solution.py
# 284 Peeking Iterator: all checks passed
```

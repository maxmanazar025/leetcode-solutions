# 703. Kth Largest Element in a Stream

![Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e) ![Heap](https://img.shields.io/badge/Topic-Heap%20%2F%20Priority%20Queue-3b82f6) ![O(log k)](https://img.shields.io/badge/add-O(log%20k)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/kth-largest-element-in-a-stream/) · 📄 [solution.py](solution.py)

## Masala

Ma'lumotlar oqimidagi **k-chi eng katta** qiymatni kuzatuvchi `KthLargest` klassini yozing:

- `KthLargest(k, nums)` — `k` va boshlang'ich qiymatlar bilan yaratiladi.
- `add(val)` — oqimga `val` ni qo'shadi va hozirgacha kelgan qiymatlar ichidagi k-chi eng kattasini qaytaradi.

"K-chi eng katta" saralangan tartib bo'yicha olinadi: **takrorlar alohida sanaladi** (`[7, 7, 7]` da 2-chi eng katta = 7).

Cheklovlar: `0 <= nums.length <= 10^4`, `1 <= k <= nums.length + 1`, `-10^4 <= val <= 10^4`, ko'pi bilan `10^4` ta `add`. `add` javob qaytarganda oqimda kamida `k` ta qiymat bo'ladi.

Real hayotdagi o'xshashi: reytingdagi **Top-k** (masalan, imtihonda 3-o'rindagi ball).

## Input/Output formati

```text
operations = ["KthLargest", "add", "add", "add", "add", "add"]
arguments  = [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]
output     = [null,       4,     5,     5,     8,     8]
```

### Qadam-baqadam tahlil (k = 3)

Heap'da faqat eng katta 3 ta qiymat turadi. `heap[0]` ulardan eng kichigi, ya'ni javob.

| Chaqiruv | Nima bo'ldi | Heap (top-3) | Natija |
|----------|-------------|--------------|--------|
| `KthLargest(3, [4,5,8,2])` | 2 sig'madi (4 dan kichik) | `{4, 5, 8}` | `null` |
| `add(3)` | 3 < 4, tashlab yuborildi | `{4, 5, 8}` | `4` |
| `add(5)` | 5 > 4, 4 o'rniga | `{5, 5, 8}` | `5` |
| `add(10)` | 10 > 5, bitta 5 o'rniga | `{5, 8, 10}` | `5` |
| `add(9)` | 9 > 5, 5 o'rniga | `{8, 9, 10}` | `8` |
| `add(4)` | 4 < 8, tashlab yuborildi | `{8, 9, 10}` | `8` |

## G'oya: k o'lchamli min-heap

Hamma qiymatni saqlash shart emas. **Eng katta `k` tasi** yetadi:

- Ulardan eng kichigi k-chi eng katta qiymat. Min-heap uni doim `heap[0]` da ushlaydi.
- Yangi qiymat `heap[0]` dan kichik bo'lsa, u endi hech qachon top-k ga kira olmaydi, shuning uchun tashlab yuboriladi.
- Kattaroq bo'lsa, `heapq.heapreplace` eng kichigini olib, yangisini qo'yadi (bitta sift).

```python
def _push(self, val: int) -> None:
    if len(self._heap) < self._k:
        heapq.heappush(self._heap, val)
    elif val > self._heap[0]:
        heapq.heapreplace(self._heap, val)
```

## OOP dizayn qarorlari

- **Nega min-heap, max-heap emas?** Max-heap'da k-chi elementga yetish uchun `k` marta pop qilish kerak bo'lardi. Min-heap'da esa javob tayyor turadi: `heap[0]`, O(1).
- **Yagona `_push` yordamchi metodi.** Konstruktor va `add` bir xil qoidani ishlatadi, mantiq bitta joyda.
- **`heapreplace` va `heappush` + `heappop`.** Natija bir xil, lekin `heapreplace` bitta sift bilan ishlaydi.
- **`k` ni tekshirish.** `k < 1` mantiqsiz, shuning uchun `ValueError` ko'tariladi.
- **`nums` da `k` dan kam qiymat bo'lishi mumkin** (`k = nums.length + 1`). Heap birinchi `add` larda to'lib boradi.
- **`__slots__`** va yashirin `_heap`/`_k` invariantni ("heap'da ko'pi bilan k ta eng katta qiymat") tashqaridan buzishdan saqlaydi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `__init__` | O(n log k) | O(k) |
| `add` | O(log k) | — |

Oqim qancha uzun bo'lmasin, xotira **O(k)**: kerakmas qiymatlar darhol tashlab yuboriladi.

## Muqobil yondashuvlar

| Usul | `add` | Xotira | Izoh |
|------|-------|--------|------|
| Har safar `sorted()` | O(n log n) | O(n) | Eng oddiy, lekin sekin |
| Saralangan ro'yxat + `bisect.insort` | O(n) | O(n) | Qo'shish elementlarni siljitadi |
| **k o'lchamli min-heap** | **O(log k)** | **O(k)** | Optimal |

## Muhim xulosalar

- "Top-k" savoli ko'pincha **teskari heap** bilan yechiladi: eng kattalar uchun min-heap, eng kichiklar uchun max-heap.
- Heap o'lchamini `k` bilan cheklash vaqtni ham, xotirani ham `n` ga emas, `k` ga bog'liq qiladi.
- Xuddi shu g'oya [295. Find Median from Data Stream](../07_0295_find_median_from_data_stream/) da ikki heap bilan ishlatilgan.

## Ishga tushirish

```bash
python solution.py
# 703 Kth Largest Element in a Stream: all checks passed
```

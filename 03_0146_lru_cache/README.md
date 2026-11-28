# 146. LRU Cache

![Medium](https://img.shields.io/badge/Difficulty-Medium-f59e0b) ![Design](https://img.shields.io/badge/Topic-Hash%20Map%20%2B%20Doubly%20Linked%20List-3b82f6) ![O(1)](https://img.shields.io/badge/Time-O(1)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/lru-cache/) · 📄 [solution.py](solution.py)

## Masala

Sig'imi `capacity` bo'lgan **LRU (Least Recently Used)** kesh yozing:

- `get(key)` — kalit bo'lsa, qiymatini qaytaradi, aks holda `-1`.
- `put(key, value)` — kalitni qo'shadi yoki yangilaydi. Kesh to'lib ketsa, **eng uzoq vaqt ishlatilmagan** kalit chiqarib tashlanadi.
- Ikkala operatsiya ham **O(1)** o'rtacha vaqtda ishlashi shart.

Cheklovlar: `1 <= capacity <= 3000`, `0 <= key <= 10^4`, `0 <= value <= 10^5`, ko'pi bilan `2 * 10^5` chaqiruv.

## Input/Output tahlili

```text
operations = ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
arguments  = [[2],        [1,1], [2,2], [1],   [3,3], [2],   [4,4], [1],   [3],   [4]]
output     = [null,       null,  null,  1,     null,  -1,    null,  -1,    3,     4]
```

Ro'yxat tartibi: chapda — eng yangi (MRU), o'ngda — eng eski (LRU).

| # | Chaqiruv | Natija | Ro'yxat (MRU → LRU) | Izoh |
|---|----------|--------|---------------------|------|
| 0 | `LRUCache(2)` | `null` | `[]` | |
| 1 | `put(1, 1)` | `null` | `[1]` | |
| 2 | `put(2, 2)` | `null` | `[2, 1]` | |
| 3 | `get(1)` | `1` | `[1, 2]` | 1 boshiga ko'chdi |
| 4 | `put(3, 3)` | `null` | `[3, 1]` | to'la → LRU = 2 chiqarildi |
| 5 | `get(2)` | `-1` | `[3, 1]` | 2 yo'q |
| 6 | `put(4, 4)` | `null` | `[4, 3]` | LRU = 1 chiqarildi |
| 7 | `get(1)` | `-1` | `[4, 3]` | |
| 8 | `get(3)` | `3` | `[3, 4]` | |
| 9 | `get(4)` | `4` | `[4, 3]` | |

## Arxitektura: Hash Map + Doubly Linked List (Composition)

```text
 _map: dict[int, _Node]
   1 ──────────────┐        2 ───────────────┐
                   ▼                         ▼
 ┌──────┐     ┌─────────┐     ┌─────────┐     ┌──────┐
 │ head │ ⇄  │ (1, 1)  │ ⇄  │ (2, 2)  │ ⇄  │ tail │
 └──────┘     └─────────┘     └─────────┘     └──────┘
 sentinel      MRU               LRU           sentinel
```

Hech bir tuzilma yolg'iz o'zi yetmaydi:

| Tuzilma | `key` bo'yicha qidirish | Tartibni yangilash / eng eskini topish |
|---------|------------------------|-----------------------------------------|
| Faqat `dict` | O(1) | ❌ "qaysi biri eng eski?" — O(n) |
| Faqat linked list | ❌ O(n) | O(1) |
| **`dict` + doubly linked list** | **O(1)** | **O(1)** |

`LRUCache` bu ikki komponentni **o'z ichiga oladi (composition)**: `dict` dan meros olmaydi, `_Node` larni ishlatadi. Tashqi API (`get`/`put`) ichki tuzilmani yashiradi.

### `_Node` klassi

```python
class _Node:
    __slots__ = ("key", "value", "prev", "next")
```

- **`key` tugunda ham saqlanadi.** Ro'yxat oxiridan tugunni olib tashlaganda (`_pop_tail`), uni `dict` dan ham o'chirish uchun kalitni bilish kerak.
- **`prev` va `next` ikkalasi ham bor (doubly).** Tugunni o'rtadan uzish uchun uning oldingi qo'shnisini bilish kerak. Singly linked list'da buning uchun O(n) yurish talab qilinardi.
- **`__slots__`** minglab tugunlarda xotirani sezilarli tejaydi.
- Pastki chiziq (`_Node`) bu klass modulning ichki tafsiloti ekanini bildiradi.

### Sentinel (dummy) `head` va `tail`

`head` va `tail` hech qachon o'chirilmaydigan "soxta" tugunlar, haqiqiy tugunlar doim ularning orasida turadi. Shu tufayli har bir tugunda **doim** `prev` va `next` mavjud, va `if node is first`, `if list is empty` kabi chegaraviy shartlar kerak bo'lmaydi: barcha amallar 2–4 ta pointer almashtirishdan iborat.

### Yordamchi metodlar (hammasi O(1))

```python
def _remove(self, node):          # A ⇄ node ⇄ B   →   A ⇄ B
    node.prev.next = node.next
    node.next.prev = node.prev

def _add_to_head(self, node):     # head ⇄ X   →   head ⇄ node ⇄ X
    node.prev = self._head
    node.next = self._head.next
    self._head.next.prev = node
    self._head.next = node

def _move_to_head(self, node):    # "ishlatildi" belgisi
    self._remove(node)
    self._add_to_head(node)

def _pop_tail(self):              # eng eski haqiqiy tugun = tail.prev
    node = self._tail.prev
    self._remove(node)
    return node
```

### `get` va `put` oqimi

- **`get(key)`:** `dict` da yo'q bo'lsa `-1`. Bor bo'lsa `_move_to_head(node)` qilib, `node.value` qaytariladi.
- **`put(key, value)`:**
  1. Kalit bor bo'lsa, qiymat yangilanadi va `_move_to_head` qilinadi (eviction yo'q).
  2. Yangi kalit bo'lib, kesh to'la bo'lsa, `lru = _pop_tail()` va `del _map[lru.key]`.
  3. Yangi `_Node` yaratilib, `dict` ga va ro'yxat boshiga qo'shiladi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `get` | O(1) | O(1) |
| `put` | O(1) | O(1) qo'shimcha |
| Umumiy xotira | — | O(capacity) |

## Muhim xulosalar

- **Composition:** murakkab talabni (tez qidirish + tartib) bittadan vazifani bajaradigan kichik komponentlarga bo'lish.
- Sentinel tugunlar linked list kodidagi chegaraviy shartlarni yo'qotadi: kod qisqaroq bo'ladi va xatolar kamayadi.
- Pythonda `collections.OrderedDict` (`move_to_end`, `popitem(last=False)`) bilan qisqa yechim ham bor. Ammo intervyuda odatda shu ichki mexanizmni o'zingiz yozib berishingiz kutiladi. Aynan shu tuzilma Redis, CPU keshlari va CDN'lardagi LRU siyosatlarining asosidir.

## Ishga tushirish

```bash
python solution.py
# 146 LRU Cache: all checks passed
```

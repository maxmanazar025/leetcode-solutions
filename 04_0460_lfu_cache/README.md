# 460. LFU Cache

![Hard](https://img.shields.io/badge/Difficulty-Hard-ef4444) ![Design](https://img.shields.io/badge/Topic-Hash%20Map%20%2B%20Frequency%20Buckets-3b82f6) ![O(1)](https://img.shields.io/badge/Time-O(1)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/lfu-cache/) · 📄 [solution.py](solution.py)

## Masala

Sig'imi `capacity` bo'lgan **LFU (Least Frequently Used)** kesh yozing:

- `get(key)` — kalit bo'lsa, qiymatini qaytaradi, aks holda `-1`. Har bir muvaffaqiyatli `get` kalitning **foydalanish hisoblagichini (frequency)** 1 ga oshiradi.
- `put(key, value)` — kalitni qo'shadi yoki yangilaydi (yangilash ham foydalanish hisoblanadi). Kesh to'la bo'lsa, **eng kam ishlatilgan** kalit chiqariladi. Bunday kalitlar bir nechta bo'lsa (**tie**), ular orasidan **eng uzoq vaqt ishlatilmagani (LRU)** chiqariladi.
- Ikkala operatsiya ham **O(1)** o'rtacha vaqtda.

Cheklovlar: `1 <= capacity <= 10^4`, `0 <= key <= 10^5`, `0 <= value <= 10^9`, ko'pi bilan `2 * 10^5` chaqiruv. Yechim `capacity == 0` holatini ham to'g'ri qayta ishlaydi (pastga qarang).

## Input/Output tahlili

```text
operations = ["LFUCache", "put", "put", "get", "put", "get", "get", "put", "get", "get", "get"]
arguments  = [[2],        [1,1], [2,2], [1],   [3,3], [2],   [3],   [4,4], [1],   [3],   [4]]
output     = [null,       null,  null,  1,     null,  -1,    3,     null,  -1,    3,     4]
```

`cnt(k)` — kalitning chastotasi. Listlar ichida chapda eng yangisi turadi.

| # | Chaqiruv | Natija | `freq_to_list` | `min_freq` | Izoh |
|---|----------|--------|----------------|-----------|------|
| 0 | `LFUCache(2)` | `null` | `{}` | 0 | |
| 1 | `put(1, 1)` | `null` | `{1: [1]}` | 1 | |
| 2 | `put(2, 2)` | `null` | `{1: [2, 1]}` | 1 | |
| 3 | `get(1)` | `1` | `{1: [2], 2: [1]}` | 1 | cnt(1) = 2 |
| 4 | `put(3, 3)` | `null` | `{1: [3], 2: [1]}` | 1 | to'la → freq 1 dagi yagona kalit 2 chiqarildi |
| 5 | `get(2)` | `-1` | o'zgarmadi | 1 | |
| 6 | `get(3)` | `3` | `{2: [3, 1]}` | 2 | freq 1 bo'shadi → `min_freq` = 2 |
| 7 | `put(4, 4)` | `null` | `{1: [4], 2: [3]}` | 1 | freq 2 da tie (1 va 3) → LRU = 1 chiqarildi |
| 8 | `get(1)` | `-1` | o'zgarmadi | 1 | |
| 9 | `get(3)` | `3` | `{1: [4], 3: [3]}` | 1 | |
| 10 | `get(4)` | `4` | `{2: [4], 3: [3]}` | 2 | |

## Arxitektura

```text
key_to_node                     freq_to_list
┌───┬────────┐                  freq 1:  head ⇄ (4) ⇄ tail
│ 3 │ ──────►│ (3, v, freq=2)   freq 2:  head ⇄ (3) ⇄ (1) ⇄ tail
│ 4 │ ──────►│ (4, v, freq=1)                MRU ──────► LRU
└───┴────────┘                  min_freq = 1
```

| Komponent | Vazifasi | Nega kerak |
|-----------|----------|-----------|
| `_Node(key, value, freq)` | Bitta yozuv | `freq` tugunda saqlanadi → qaysi listda turgani O(1) da ma'lum |
| `_DoublyLinkedList` | Bitta chastotadagi kalitlar, **recency** tartibida | Tie bo'lganda LRU = `pop_last()`, o'rtadan o'chirish O(1) |
| `key_to_node: dict` | `key → _Node` | O(1) qidirish |
| `freq_to_list: dict` | `freq → _DoublyLinkedList` | "Chastotasi f bo'lgan kalitlar" guruhini O(1) da olish |
| `min_freq: int` | Hozirgi eng kichik chastota | Qurbonni (victim) qidirmasdan O(1) da topish |

Bu aslida LRU Cache g'oyasining (146-masala) kengaytmasi: **har bir chastota uchun alohida LRU ro'yxati** va ular orasida `min_freq` ko'rsatkichi.

### `_touch(node)` — har bir foydalanish

1. Tugunni `freq_to_list[node.freq]` dan uzish.
2. Shu list bo'shab qolsa: uni lug'atdan o'chirish. Agar u `min_freq` ga teng bo'lsa, `min_freq += 1`, chunki eng kam chastotali yagona tugun endi `freq + 1` ga o'tyapti.
3. `node.freq += 1` va tugunni yangi chastota listining **boshiga** qo'yish (eng yangi).

### `put` — eviction mantiqi

1. `capacity == 0` bo'lsa, darhol `return` (pastga qarang).
2. Kalit bor bo'lsa: `value` yangilanadi va `_touch` qilinadi (yangilash ham foydalanish).
3. Yangi kalit bo'lib, kesh to'la bo'lsa:
   - `victim = freq_to_list[min_freq].pop_last()`. Bu **eng kam chastota** va shu chastota ichida **eng eski (LRU)** tugun.
   - `del key_to_node[victim.key]`. List bo'shab qolsa, u ham o'chiriladi.
4. Yangi tugun `freq = 1` bilan 1-chastota listining boshiga qo'shiladi va **`min_freq = 1`**. Yangi kalit doim eng kichik chastotaga ega, shuning uchun `min_freq` ni qayta hisoblash shart emas.

`min_freq` ni hech qachon "eng kichik kalitni qidirish" orqali hisoblamaymiz. U faqat ikki joyda o'zgaradi: `_touch` da (+1) va yangi kalit qo'shilganda (=1). Shuning uchun hamma narsa O(1).

### `capacity == 0` holati

Sig'imi nol bo'lgan kesh hech narsa saqlay olmaydi. Bu tekshiruv bo'lmasa, `put` "to'la" shartiga tushadi (`0 == 0`) va bo'sh `freq_to_list[min_freq]` dan element olishga urinib, `KeyError` beradi. Shuning uchun `put` boshida `if capacity == 0: return`, `get` esa doim `-1` qaytaradi.

### Muqobil: `OrderedDict` frequency buckets

`_DoublyLinkedList` o'rniga `collections.OrderedDict` ham ishlatsa bo'ladi: `od[key] = node` (oxiriga qo'shish) va `od.popitem(last=False)` (eng eskini olish), ikkalasi ham O(1). Bu yerda o'z listimiz yozilgan, chunki u ichki mexanizmni ochiq ko'rsatadi va `_Node` ni 146-masala bilan bir xil uslubda saqlaydi.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `get` | O(1) | O(1) |
| `put` | O(1) | O(1) qo'shimcha |
| Umumiy xotira | — | O(capacity): har bir kalitga 1 tugun + ko'pi bilan `capacity` ta list |

## Muhim xulosalar

- **Murakkab invariantni bir nechta oddiy tuzilmaga bo'lish:** `dict` (qidirish) + chastota bo'yicha guruhlar (LFU) + har bir guruh ichida recency tartibi (LRU tie-break) + `min_freq` (O(1) eviction).
- Har bir operatsiyadan keyin invariantlar saqlanishi kerak: har bir tugun aynan `freq_to_list[node.freq]` ichida turadi, `min_freq` esa mavjud eng kichik chastotaga teng.
- Chegaraviy holatlar (`capacity == 0`, bo'shab qolgan list, mavjud kalitni yangilash) "Hard" masalalarda asosiy xato manbai, shuning uchun ular alohida test qilingan.

## Ishga tushirish

```bash
python solution.py
# 460 LFU Cache: all checks passed
```

# LeetCode Solutions: OOP Design & DSA

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Problems](https://img.shields.io/badge/Problems-15-f59e0b) ![Focus](https://img.shields.io/badge/Focus-OOP%20Design%20%2B%20DSA-8b5cf6) ![Tests](https://img.shields.io/badge/Self--checks-passing-22c55e)

Backend muhandislikda eng ko'p uchraydigan **"design" masalalari** bo'yicha tartiblangan yechimlar. Har bir yechim intervyu darajasida tushuntirilgan.

> Muallif: **Maxmanazar Sultonov** — Backend Developer · [Portfolio](https://maxmanazar025.github.io) · [GitHub](https://github.com/maxmanazar025)

## 📋 Masalalar jadvali

| # | LeetCode | Qiyinlik | OOP / DSA mavzusi | Time | Space | Papka |
|---|----------|----------|-------------------|------|-------|-------|
| 01 | [1603. Design Parking System](https://leetcode.com/problems/design-parking-system/) | 🟢 Easy | Inkapsulyatsiya, ma'lumotga asoslangan dizayn (`slots` list) | O(1) | O(1) | [`01_1603_design_parking_system`](01_1603_design_parking_system/) |
| 02 | [705. Design HashSet](https://leetcode.com/problems/design-hashset/) | 🟢 Easy | Hash table, separate chaining, load factor va rehash | O(1) avg | O(n + m) | [`02_0705_design_hashset`](02_0705_design_hashset/) |
| 03 | [146. LRU Cache](https://leetcode.com/problems/lru-cache/) | 🟡 Medium | Composition: hash map + doubly linked list, sentinel tugunlar | O(1) | O(capacity) | [`03_0146_lru_cache`](03_0146_lru_cache/) |
| 04 | [460. LFU Cache](https://leetcode.com/problems/lfu-cache/) | 🔴 Hard | Frequency buckets + LRU tie-break, `min_freq` invarianti | O(1) | O(capacity) | [`04_0460_lfu_cache`](04_0460_lfu_cache/) |
| 05 | [232. Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | 🟢 Easy | Ikki stack bilan navbat, lazy ko'chirish, amortizatsiyalangan tahlil | O(1) amortized | O(n) | [`05_0232_implement_queue_using_stacks`](05_0232_implement_queue_using_stacks/) |
| 06 | [706. Design HashMap](https://leetcode.com/problems/design-hashmap/) | 🟢 Easy | Hash table, separate chaining, tub son bucket soni | O(1) avg | O(n + m) | [`06_0706_design_hashmap`](06_0706_design_hashmap/) |
| 07 | [295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | 🔴 Hard | Ikki heap, balans invariantlari | O(log n) add, O(1) median | O(n) | [`07_0295_find_median_from_data_stream`](07_0295_find_median_from_data_stream/) |
| 08 | [895. Maximum Frequency Stack](https://leetcode.com/problems/maximum-frequency-stack/) | 🔴 Hard | Har chastotaga alohida stack, `max_freq` invarianti | O(1) | O(n) | [`08_0895_maximum_frequency_stack`](08_0895_maximum_frequency_stack/) |
| 09 | [284. Peeking Iterator](https://leetcode.com/problems/peeking-iterator/) | 🟡 Medium | Abstraction: `ABC` interfeys, Decorator, bir elementli bufer | O(1) | O(1) | [`09_0284_peeking_iterator`](09_0284_peeking_iterator/) |
| 10 | [225. Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | 🟢 Easy | Bitta queue, push paytida aylantirish | O(n) push, O(1) pop | O(n) | [`10_0225_implement_stack_using_queues`](10_0225_implement_stack_using_queues/) |
| 11 | [155. Min Stack](https://leetcode.com/problems/min-stack/) | 🟡 Medium | Har elementga joriy minimumni biriktirish, invariant | O(1) | O(n) | [`11_0155_min_stack`](11_0155_min_stack/) |
| 12 | [933. Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | 🟢 Easy | Queue bilan sliding window, amortizatsiyalangan tahlil | O(1) amortized | O(W), W ≤ 3001 | [`12_0933_number_of_recent_calls`](12_0933_number_of_recent_calls/) |
| 13 | [703. Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | 🟢 Easy | k o'lchamli min-heap, Top-k invarianti | O(log k) add | O(k) | [`13_0703_kth_largest_element_in_a_stream`](13_0703_kth_largest_element_in_a_stream/) |
| 14 | [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | 🟡 Medium | Composition: `_TrieNode` daraxti, `is_end` bayrog'i, umumiy `_find` | O(L) | O(jami belgilar) | [`14_0208_implement_trie`](14_0208_implement_trie/) |
| 15 | [981. Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | 🟡 Medium | Hash map + binary search (`bisect_right`), versiyalangan qiymatlar | O(1) set, O(log n) get | O(set chaqiruvlari) | [`15_0981_time_based_key_value_store`](15_0981_time_based_key_value_store/) |

*n — saqlangan elementlar soni, m — bucketlar soni.*

## 🧭 Muhandislik yondashuvi

Har bir masala bir xil tartibda yechilgan:

1. **Kontrakt.** API va chegaraviy holatlar aniqlanadi: nima qaytadi, bo'sh holat, `capacity == 0`, noto'g'ri kirish.
2. **Holat modeli.** Qaysi ma'lumot saqlanadi va qaysi operatsiya qaysi tuzilmadan O(1) talab qiladi. Ko'pincha javob bitta tuzilma emas, **bir nechtasining kompozitsiyasi** bo'ladi.
3. **Invariantlar.** Har bir operatsiyadan keyin nima doim to'g'ri bo'lishi kerak (masalan, "har bir tugun aynan o'z chastotasi listida turadi").
4. **Toza OOP:**
   - type hints;
   - `__slots__`;
   - ichki tafsilotlar `_private` nomlar bilan yashirilgan;
   - har bir metodda murakkablik ko'rsatilgan docstring;
   - mantiq bitta joyda.
5. **Tekshiruv.** LeetCode misollari va chegaraviy holatlar har bir `solution.py` ichida `assert` bilan yozilgan.

Har bir papka tuzilishi:

```text
NN_XXXX_problem_name/
├── solution.py   # type hints, docstring, murakkablik izohlari + self-check'lar
└── README.md     # masala, input/output tahlili, dizayn qarorlari, murakkablik, xulosalar
```

Papka nomlaridagi `NN_` prefiksi o'rganish tartibini (Easy → Hard) saqlaydi. 4 xonali LeetCode raqami esa fayllarni alifbo bo'yicha tartiblashda adashtirmaydi.

## 🧩 LeetCode "design" formatini o'qish

```text
["LRUCache", "put", "put", "get"]   ← chaqiriladigan metodlar
[[2],        [1,1], [2,2], [1]]     ← har biriga mos argumentlar
[null,       null,  null,  1]       ← natijalar
```

Birinchi element — konstruktor (`__init__`). U hech narsa qaytarmaydi, shuning uchun natijada `null` (Python'da `None`) turadi. `-> None` qaytaradigan boshqa metodlar ham `null` beradi. Har bir `solution.py` dagi `run(operations, arguments)` funksiyasi shu formatni to'g'ridan-to'g'ri qayta ishlaydi.

## ▶️ Ishga tushirish

Python 3.10+ kerak, tashqi kutubxonalar ishlatilmagan.

```bash
git clone https://github.com/maxmanazar025/leetcode-solutions.git
cd leetcode-solutions

# bitta masala
python 03_0146_lru_cache/solution.py

# hammasi
for f in */solution.py; do python "$f"; done
```

## 🗺️ Keyingi qadamlar

Rejadagi mavzular:
- Design Twitter (355)

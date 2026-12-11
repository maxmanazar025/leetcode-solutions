# 208. Implement Trie (Prefix Tree)

![Medium](https://img.shields.io/badge/Difficulty-Medium-f59e0b) ![Trie](https://img.shields.io/badge/Topic-Trie%20%2F%20Tree-3b82f6) ![O(L)](https://img.shields.io/badge/Time-O(L)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/) · 📄 [solution.py](solution.py)

## Masala

**Trie** (prefiks daraxti) yozing:

- `Trie()` — bo'sh daraxt.
- `insert(word)` — so'zni qo'shadi.
- `search(word)` — aynan shu so'z qo'shilgan bo'lsa `true`.
- `startsWith(prefix)` — shu prefiks bilan boshlanadigan biror so'z bo'lsa `true`.

Cheklovlar: `1 <= word.length, prefix.length <= 2000`, faqat kichik lotin harflari, jami ko'pi bilan `3 * 10^4` ta chaqiruv.

Real hayotdagi o'xshashi: qidiruvdagi **autocomplete**, buyruqlar va marshrutlarni prefiks bo'yicha topish.

## Input/Output formati

```text
operations = ["Trie", "insert",  "search",  "search", "startsWith", "insert", "search"]
arguments  = [[],     ["apple"], ["apple"], ["app"],  ["app"],      ["app"],  ["app"]]
output     = [null,   null,      true,      false,    true,         null,     true]
```

### Qadam-baqadam tahlil

`*` belgisi shu tugunda so'z tugashini (`is_end = True`) bildiradi.

| Chaqiruv | Daraxt | Natija | Izoh |
|----------|--------|--------|------|
| `insert("apple")` | `a → p → p → l → e*` | `null` | 5 ta yangi tugun |
| `search("apple")` | — | `true` | Yo'l bor, `e` da `is_end` |
| `search("app")` | — | `false` | Yo'l bor, lekin 2-`p` da `is_end = False` |
| `startsWith("app")` | — | `true` | Yo'lning o'zi yetarli |
| `insert("app")` | `a → p → p* → l → e*` | `null` | Yangi tugun yo'q, faqat belgi qo'yildi |
| `search("app")` | — | `true` | Endi 2-`p` da `is_end = True` |

## Arxitektura: Composition

```text
            root
             │ a
             ●
             │ p
             ●
             │ p
             ●*        ← "app" shu yerda tugaydi
             │ l
             ●
             │ e
             ●*        ← "apple" shu yerda tugaydi
```

```python
class _TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_end = False
```

- **Har bir tugun o'zi ham kichik daraxt:** `children` harfdan keyingi tugunga xarita, `is_end` esa "bu yerda so'z tugaydi" belgisi.
- **`Trie` faqat ildizni (root) saqlaydi** va API'ni beradi. Ichki tuzilma `_TrieNode` ga inkapsulyatsiya qilingan.
- **Ildiz bo'sh prefiksni bildiradi**, shuning uchun hech qachon so'z tugashi bo'lmaydi.

### `search` va `startsWith` farqi

Ikkalasi ham bitta umumiy yurish (`_find`) dan foydalanadi:

```python
def search(self, word: str) -> bool:
    node = self._find(word)
    return node is not None and node.is_end   # so'z aynan shu yerda tugashi kerak

def startsWith(self, prefix: str) -> bool:
    return self._find(prefix) is not None     # yo'lning mavjudligi yetarli
```

Yurish mantiqi bitta joyda: ikki metod faqat oxirgi shart bilan farq qiladi, kod takrorlanmaydi.

## OOP dizayn qarorlari

- **`dict` va 26 elementli massiv.** Massiv (`[None] * 26`) biroz tezroq, lekin har bir tugun 26 ta joy egallaydi, ko'pchiligi bo'sh qoladi. `dict` faqat mavjud harflarni saqlaydi va boshqa alifbolarda ham (masalan, kirill yoki Unicode) o'zgarishsiz ishlaydi.
- **`__slots__`** minglab tugunlarda xotirani sezilarli tejaydi.
- **`is_end` alohida bayroq.** Usiz `"app"` va `"apple"` ni ajratib bo'lmaydi: `"app"` yo'li `"apple"` ning bir qismi.
- **`startsWith` (camelCase)** LeetCode API'si talab qilgani uchun shunday nomlangan.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `insert` | O(L) | O(L) yangi tugun, eng yomon holatda |
| `search` | O(L) | O(1) |
| `startsWith` | O(L) | O(1) |

`L` — so'z yoki prefiks uzunligi. Vaqt saqlangan so'zlar **soniga bog'liq emas**: 10 ta yoki 1 million so'z bo'lsa ham, `"app"` ni qidirish 3 qadam.

Xotira eng yomon holatda barcha so'zlar uzunliklari yig'indisiga teng. Umumiy prefikslar bo'lsa, ular bir marta saqlanadi.

## Muqobil yondashuvlar

| Usul | `search` | `startsWith` | Izoh |
|------|----------|--------------|------|
| `set` | O(L) o'rtacha | O(n · L) | Prefiks uchun hamma so'zni tekshirish kerak |
| Saralangan ro'yxat + `bisect` | O(L log n) | O(L log n) | Qo'shish O(n) |
| **Trie** | **O(L)** | **O(L)** | Prefiks so'rovlari uchun optimal |

## Muhim xulosalar

- Savol **prefiks** haqida bo'lsa (autocomplete, lug'at, IP routing), Trie odatda to'g'ri tanlov.
- Composition: murakkab tuzilma oddiy, bir xil tugunlardan yig'iladi.
- Umumiy yurishni (`_find`) bir marta yozib, metodlarni faqat yakuniy shart bilan farqlash, ya'ni DRY tamoyili.

## Ishga tushirish

```bash
python solution.py
# 208 Implement Trie: all checks passed
```

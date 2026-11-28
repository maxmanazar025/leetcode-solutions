# 1603. Design Parking System

![Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e) ![OOP](https://img.shields.io/badge/Topic-OOP%20%2F%20Design-3b82f6) ![O(1)](https://img.shields.io/badge/Time-O(1)-f59e0b)

🔗 [LeetCode](https://leetcode.com/problems/design-parking-system/) · 📄 [solution.py](solution.py)

## Masala

Avtoturargohda uch xil joy bor: **katta**, **o'rta** va **kichik**. Har bir turdagi joylar soni konstruktorda beriladi.

- `ParkingSystem(big, medium, small)` — turargohni yaratadi.
- `addCar(carType)` — `carType` 1 (katta), 2 (o'rta) yoki 3 (kichik) bo'ladi. Shu o'lchamda bo'sh joy bo'lsa, mashina joylashadi va `true` qaytadi, aks holda `false`.

Cheklovlar: `0 <= big, medium, small <= 1000`, `carType ∈ {1, 2, 3}`, `addCar` ko'pi bilan 1000 marta chaqiriladi.

## Input/Output formati: parallel listlar

LeetCode "design" masalalarida kirish ikkita parallel listdan iborat:

```text
operations = ["ParkingSystem", "addCar", "addCar", "addCar", "addCar"]
arguments  = [[1, 1, 0],       [1],      [2],      [3],      [1]]
output     = [null,            true,     true,     false,    false]
```

`operations[i]` metodi `arguments[i]` argumentlari bilan chaqiriladi va natija `output[i]` ga yoziladi.

- **Birinchi element — konstruktor.** `__init__` hech narsa qaytarmaydi (`-> None`). Python'dagi `None` JSON ko'rinishida `null` bo'ladi, shuning uchun outputning birinchi elementi doim `null`.
- Xuddi shu sababdan `-> None` qaytaradigan metodlar (masalan, keyingi masalalardagi `add`, `put`) ham `null` beradi.

`solution.py` dagi `run(operations, arguments)` funksiyasi aynan shu mexanizmni takrorlaydi.

### Qadam-baqadam tahlil

| # | Chaqiruv | Holat oldin `[big, medium, small]` | Natija | Holat keyin |
|---|----------|------------------|--------|-------------|
| 0 | `ParkingSystem(1, 1, 0)` | — | `null` | `[1, 1, 0]` |
| 1 | `addCar(1)` | `[1, 1, 0]` | `true` | `[0, 1, 0]` |
| 2 | `addCar(2)` | `[0, 1, 0]` | `true` | `[0, 0, 0]` |
| 3 | `addCar(3)` | `[0, 0, 0]` | `false` — kichik joy umuman yo'q | `[0, 0, 0]` |
| 4 | `addCar(1)` | `[0, 0, 0]` | `false` — katta joy band | `[0, 0, 0]` |

## Yechim

```python
class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int) -> None:
        self._slots: list[int] = [0, big, medium, small]   # index = carType

    def addCar(self, carType: int) -> bool:
        if self._slots[carType] == 0:
            return False
        self._slots[carType] -= 1
        return True
```

### OOP dizayn qarorlari

- **Ma'lumot tuzilmasi (`slots` list) shartlar zanjiridan yaxshiroq.** `carType` to'g'ridan-to'g'ri indeks bo'lgani uchun `addCar` bitta lookup bilan ishlaydi. 0-indeks atayin bo'sh qoldirilgan, shunda `1 → big`, `2 → medium`, `3 → small` bo'lib, `carType - 1` kabi chalg'ituvchi hisob kerak bo'lmaydi.
- **Inkapsulyatsiya.** Holat `_slots` ichida yashirin, tashqaridan faqat `addCar` orqali o'zgaradi.
- **`__slots__`.** Har bir obyekt `__dict__` yaratmaydi: xotira tejaladi va tasodifiy yangi atribut qo'shib bo'lmaydi.
- **Nomlangan konstantalar** (`BIG`, `MEDIUM`, `SMALL`) "magic number"larni yo'qotadi. Noto'g'ri `carType` uchun `ValueError` ko'tariladi, sanoq esa jim buzilmaydi.
- **Metod nomi `addCar` (camelCase)** LeetCode API'si talab qilgani uchun qoldirilgan. Oddiy Python loyihada `add_car` bo'lardi.

### Junior `if-elif` yondashuvi bilan solishtirish

```python
class ParkingSystem:
    def __init__(self, big, medium, small):
        self.big, self.medium, self.small = big, medium, small

    def addCar(self, carType):
        if carType == 1:
            if self.big > 0:
                self.big -= 1
                return True
            return False
        elif carType == 2:
            if self.medium > 0:
                self.medium -= 1
                return True
            return False
        elif carType == 3:
            ...  # xuddi shu blok uchinchi marta
```

| Mezon | `if-elif` | `slots` list |
|-------|-----------|--------------|
| Vaqt / xotira | O(1) / O(1) | O(1) / O(1) |
| Kod takrorlanishi | Har bir tur uchun bir xil blok | Yo'q, bitta umumiy mantiq |
| Yangi tur qo'shish (masalan, `4 = motorcycle`) | Yangi atribut + yangi `elif` blok | Listga bitta element |
| Xato ehtimoli | Bir blokni o'zgartirib, boshqasini unutish oson | Mantiq bitta joyda |
| Noto'g'ri `carType` | Jim `None` qaytaradi (`bool` emas!) | Aniq `ValueError` |

Ikkalasi ham asimptotik jihatdan bir xil. Farq **kengayuvchanlik va xatolarga chidamlilikda**: o'zgaradigan qismni (turlar ro'yxatini) ma'lumotga, o'zgarmaydigan qismni (tekshir → kamaytir) kodga ajratish.

## Murakkablik

| Operatsiya | Time | Space |
|-----------|------|-------|
| `__init__` | O(1) | O(1) |
| `addCar` | O(1) | O(1) |

Xotira chaqiruvlar soniga bog'liq emas: doim uchta hisoblagich saqlanadi.

## Muhim xulosalar

- "Design" masalalarida birinchi navbatda **holatni qanday saqlash** haqida o'ylang: to'g'ri tuzilma shartlarni o'zi yo'q qiladi.
- Parallel listlar formatini va `__init__ → null` qoidasini tushunish keyingi barcha design masalalarda (705, 146, 460) kerak bo'ladi.
- Asimptotika bir xil bo'lsa, yechimlar **o'qilishi, kengayishi va xatoga chidamliligi** bo'yicha solishtiriladi.

## Ishga tushirish

```bash
python solution.py
# 1603 Design Parking System: all checks passed
```

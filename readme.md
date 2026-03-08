# Heavy Number Calculator 🔢

โปรแกรมคำนวณเลขหนัก (Prime & Fibonacci) โดยสาธิตการใช้งาน **asyncio**, **threading**, และ **process pool** ใน Python

---

## 📌 ฟีเจอร์หลัก

| โมดูล | ใช้สำหรับ | เหมาะกับงาน |
|---|---|---|
| `threading` | รันหลาย thread พร้อมกัน | I/O-bound tasks |
| `ProcessPoolExecutor` | แจกงานไปหลาย CPU core | CPU-bound tasks |
| `asyncio` | coroutine แบบ non-blocking | async / concurrent tasks |

---

## 🛠️ Requirements

- Python 3.10+
- ไม่มี dependency ภายนอก (ใช้ stdlib ล้วน)

---

## 🚀 วิธีรัน

```bash
python main.py
```

---

## 📂 โครงสร้างโปรเจกต์

```
heavy_calc/
├── main.py      # โค้ดหลักทั้งหมด
└── README.md    # ไฟล์นี้
```

---

## 🔍 อธิบายการทำงาน

### 1. 🧵 Threading

```python
t = threading.Thread(target=threaded_task, args=(idx, chunk))
t.start()
```

- สร้าง 4 thread แบ่งช่วงตัวเลข 1–200
- แต่ละ thread ตรวจหาเลขเฉพาะในช่วงของตัวเอง
- ใช้ `.join()` รอให้ครบทุก thread

### 2. ⚙️ Process Pool

```python
with ProcessPoolExecutor() as executor:
    results = list(executor.map(lambda r: find_primes_in_range(*r), ranges))
```

- แจกงานหาเลขเฉพาะช่วง 1–2000 ไปยัง CPU หลาย core
- เหมาะกับงาน CPU-heavy เพราะข้าม GIL ได้

### 3. ⚡ asyncio

```python
results = await asyncio.gather(*fib_tasks, *prime_tasks)
```

- รัน coroutine หลายตัวพร้อมกันด้วย `asyncio.gather()`
- ใช้ `run_in_executor()` เพื่อส่งงาน CPU-heavy ไปรันใน thread/process pool โดยไม่บล็อก event loop

---

## 💡 ความแตกต่างระหว่าง 3 วิธี

```
threading      → หลาย thread, ใช้ GIL ร่วมกัน → ดีกับ I/O
ProcessPool    → หลาย process, แต่ละตัวมี GIL ของตัวเอง → ดีกับ CPU
asyncio        → single thread, สลับงานด้วย event loop → ดีกับ async I/O
```

---

## 📊 ตัวอย่าง Output

```
==================================================
  Heavy Number Calculator
  asyncio + threading + process pool
==================================================

🧵  Threading Demo
----------------------------------------
  [Thread-1] primes in range 1–50: [2, 3, 5, 7, ...]
  [Thread-2] primes in range 51–100: [53, 59, 61, ...]
  ✅ All threads done in 0.003s

⚙️   Process Pool Demo
----------------------------------------
  Found 303 primes in range 1–2000
  ✅ Process pool done in 0.412s

⚡  asyncio Demo
----------------------------------------
  [async-1] fibonacci(30) = 832040
  [async-4] found 168 primes in 1–1000
  ✅ asyncio tasks done in 0.021s

🎉 All demos completed!
```

---

## 👤 Author

สร้างเพื่อการเรียนรู้ Python concurrency
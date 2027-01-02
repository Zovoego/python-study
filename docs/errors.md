# Python 报错手册

> 报错时翻这个。不用先懂原理，先修对，再回头理解。
> 读报错的顺序：**最后一行（错误类型）→ `line N`（哪一行）→ `^^^^` 箭头（指在哪）**。
> 不要从 `Traceback` 开始读。

---

## 0. 急救区（30 秒定位）

> 只放最常撞的 11 个。一个都对不上，再往下翻详解。

| 最后一行长这样 | 大概率是 | 第一反应 |
|---|---|---|
| `SyntaxError: unterminated string literal` | 引号没配对 | 找没闭合的引号；**中文引号 “” 也报这个** |
| `SyntaxError: expected ':'` | 少了冒号 | 上一行 `if` / `for` / `def` / `else` 末尾补 `:` |
| `SyntaxError: invalid syntax` | 语法乱 | 看这行和上一行：`=` 写成 `==`？括号没闭合？ |
| `IndentationError: expected an indented block` | 冒号后没缩进 | 下一行缩进 4 个空格 |
| `NameError: name 'x' is not defined` | 名字没定义 | 拼写？忘赋值？忘加引号？ |
| `TypeError: can only concatenate str` | 字符串 + 数字 | 要算数用 `int()`，要拼接用 `str()` |
| `TypeError: ... 'NoneType' and 'int'` | 函数没 `return` | 函数末尾加 `return` |
| `ValueError: invalid literal for int()` | 这段字不能转数字 | `"1.75"` 用 `float()`；`"15K"` 先 `replace("K", "")` |
| `IndexError: list index out of range` | 下标超了 | 下标从 0 开始，`len(a) - 1` 是最大 |
| `KeyError: 'xxx'` | 字典没这个键 | 键名拼错？用 `.get()` 兜底 |
| `AttributeError: 'str' object has no attribute` | 方法名拼错 | 看引号里那个词 |
| `FileNotFoundError` | 文件不存在 | 路径写错？先用 `os.path.exists` 判断 |

---

## 1. 速查表（十一种）

| 错误 | 一句话 | 第一反应 |
|---|---|---|
| `SyntaxError` | 语法写错 | 查引号、括号、冒号，注意中文标点 |
| `NameError` | 名字没见过 | 查拼写、有没有赋值、忘没忘加引号 |
| `TypeError` | 类型不对付 | 哪边是字符串？决定 `int()` 还是 `str()` |
| `ValueError` | 类型对，值不行 | 内容能不能转？小数要用 `float()` |
| `IndexError` | 位置不存在 | 下标从 0 开始，数一下长度 |
| `KeyError` | 键不存在 | 用 `.get()` 或先判断 `in` |
| `AttributeError` | 没这个方法 | 方法名拼错了 |
| `ZeroDivisionError` | 除以零 | 检查分母，尤其是算平均值时 |
| `FileNotFoundError` | 文件不存在 | 路径对不对？不确定就用 `try/except` |
| `IndentationError` | 缩进不对 | 统一 4 个空格，别用 Tab |
| `UnboundLocalError` | 局部变量没赋值就用 | 函数里给这名字赋过值吗？改用「参数进、return 出」 |

---

## 2. 十一种报错详解

### 1. `NameError` —— 名字没见过

```
NameError: name 'hello' is not defined. Did you mean: 'help'?
```

**什么意思**：你用了一个名字，但程序里从没定义过它。

**怎么修**：检查拼写；或者先给它赋值；或者你忘了加引号（`hello` 和 `"hello"` 是两回事）。

```python
print(hello)      # ❌ 没引号，电脑当它是一个名字
print("hello")    # ✅ 这是文字
```

---

### 2. `TypeError` —— 类型不对付

```
TypeError: can only concatenate str (not "int") to str
```

**什么意思**：两个类型不能一起做这件事。`+` 只能「字符串+字符串」或「数字+数字」。

**怎么修**：先想清楚你要什么，再选一边转换。

```python
"20" + 1                # ❌
int("20") + 1           # ✅ 21   要算数
"20" + str(1)           # ✅ "201" 要拼接
```

**另一种长相**（算术运算时）：

```
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

意思一样，只是发生在数字那边而不是字符串那边。



---

### 3. `SyntaxError` —— 语法写错

```
SyntaxError: unterminated string literal (detected at line 20)
```

**什么意思**：`unterminated` = 没结束，`string literal` = 字符串字面量。**引号没配对**。

**常见原因**：

| 现象 | 原因 |
|---|---|
| `unterminated string literal` | 少一个引号，或用了中文引号 `“”` |
| `invalid syntax` | 少了冒号、括号没闭合、写了 `=` 而不是 `==` |
| `expected ':'` | `if` / `for` / `def` 那行末尾少了冒号 |

**中文引号是重灾区**：`"` 和 `"` `"` 看起来几乎一样，但程序只认英文的 `"`。

---

### 4. `ValueError` —— 类型对，值不行

```
ValueError: invalid literal for int() with base 10: '二十'
```

**什么意思**：`int()` 能接受字符串，但这段字符串没法当数字。

**能转的**：`"20"` `"-8"` `" 30 "`（前后空格会自动忽略）
**不能转的**：`"二十"` `"abc"` `"20岁"` `""`（空字符串）`"1.75"`（整数不接受小数点）

**怎么修**：

```python
int("1.75")     # ❌ ValueError
float("1.75")   # ✅ 1.75
```

---

### 5. `IndexError` —— 位置不存在

```
IndexError: list index out of range
```

**什么意思**：你要的那个位置，列表里没有。

```python
parts = ["a", "b"]
parts[5]        # ❌ 只有 2 个元素，下标最大是 1
```

**易错点**：Python 下标从 **0** 开始。3 个元素的列表，最大下标是 2。

---

### 6. `KeyError` —— 字典里没有这个键

```
KeyError: 'salary'
```

**什么意思**：你查的键不在字典里。

```python
job = {"title": "Python 开发"}
job["salary"]                 # ❌ KeyError
job.get("salary", "面议")      # ✅ 查不到就给默认值
```

---

### 7. `AttributeError` —— 这个东西没有这个方法

```
AttributeError: 'str' object has no attribute 'uper'
```

**什么意思**：你在字符串上调用了一个不存在的方法（多半是拼错了）。

```python
"hello".uper()      # ❌ 拼错，应该是 upper
"hello".upper()     # ✅
```

**排查**：看报错里 `has no attribute 'xxx'` 的那个 `xxx`，是不是拼错了。

---

### 8. `ZeroDivisionError` —— 除以零

```
ZeroDivisionError: division by zero
```

**什么意思**：分母是 0。数学上不允许，程序里也会崩。

**什么时候会撞上**：算平均值时列表是空的、算比率时分母算出来是 0。

---

### 9. `IndentationError` —— 缩进不对

```
IndentationError: expected an indented block after 'if' statement on line 3
```

**什么意思**：Python 靠缩进划分代码块，`if` 后面必须有缩进的内容。

```python
if age >= 18:
print("成年")      # ❌ 没缩进

if age >= 18:
    print("成年")  # ✅ 四个空格
```

**规则**：统一用 **4 个空格**，不要混用 Tab 和空格。

---

### 10. `UnboundLocalError` —— 局部变量还没值就读它

```
UnboundLocalError: cannot access local variable 'count' where it is not associated with a value
```

**什么意思**：函数里给某个名字赋过值，Python 就把它判定为**局部变量**；但你在赋值之前就用了它。

```python
count = 0

def show():
    print(count)      # ❌ 报错
    count = 1         # ← 因为这一行的存在
```

**关键**：Python **在函数开始执行前**就扫完整个函数体。
只要出现 `count = ...`，这个函数里的 `count` 就全归局部，跟外面那个再无关系。

**怎么修**：

```python
# ① 只读不写 → 删掉赋值，就能读到外面的
def show():
    print(count)

# ② 要改外面的 → 参数进、return 出（推荐）
def inc(n):
    return n + 1

count = inc(count)

# ③ 别用 global（能跑，但函数被绑死在某个名字上）
```

**排查**：看函数体里**有没有**给这个名字赋值——哪怕在报错行的后面。

**还有一种更隐蔽的来源**：循环一次都没跑。

```python
def avg_salary_of(v):
    total = 0
    for job in v:
        total = total + parse_salary(job["薪资"])
        avg = total / len(v)     # ← 写在循环里
    return avg                   # ❌ 传 [] 时，循环 0 次，avg 从没赋值
```

`avg_salary_of([])` 报的也是这个错。**它不是作用域问题，是“那一行根本没轮到”。**

排查时多问一句：**这一行真的会执行吗？** 空列表、空字符串、空字典，都能让循环一次都不跑。

---

### 11. `FileNotFoundError` —— 文件不存在

```python
with open("不存在.txt", "r", encoding="utf-8") as f:
    text = f.read()
```

```
FileNotFoundError: [Errno 2] No such file or directory: '不存在.txt'
```

要么路径写错了，要么文件真没有。

**三种处理方式**：

```python
# ① 让它报错（文件必须存在时，这是对的）
with open(filename, "r", encoding="utf-8") as f:
    ...

# ② 先判断再读
import os
if os.path.exists(filename):
    with open(filename, "r", encoding="utf-8") as f:
        ...

# ③ 抓住它（推荐）
try:
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()
except FileNotFoundError:
    return []
```

**自检**：读文件前问一句「这个文件一定存在吗」。不确定就用 ③。

---

## 3. 容器速查

> ⚠️ 先记住一条最通用的：**`[ ]` 里放的是「位置」，不是「名字」。**
> 只有**字典**能放名字，列表和字符串只能放数字。
> 报错长相几乎一样，换的只是容器名：
> - `list indices must be integers or slices, not str`
> - `string indices must be integers, not 'str'`


> 你踩过的坑，一半在这张表里。

### 四种容器，长得像但脾气不同

| | 怎么写 | 能不能改 | 怎么取 | 有序吗 | 允许重复 | 空的时候写 |
|---|---|---|---|---|---|---|
| **list 列表** | `[1, 2, 3]` | 能改 | `a[0]`、`a[-1]`、`a[1:3]` | 有序 | 允许 | `[]` |
| **tuple 元组** | `(1, 2, 3)` | **不能改** | `t[0]`、拆包 `x, y = t` | 有序 | 允许 | `()` |
| **dict 字典** | `{"a": 1}` | 能改 | `d["a"]`、`d.get("a")` | 按插入顺序 | 键不能重复 | `{}` |
| **set 集合** | `{1, 2, 3}` | 能改 | **不能按位置取**，只能 `x in s` | **无序** | 不允许 | `set()` ← 不是 `{}` |

**最后一行是坑**：`{}` 是空**字典**，空**集合**必须写 `set()`。

### 取元素：先问「外面的括号是什么」

```python
a = ["a", "b"]
a[1]          # "b"        列表：数字 = 位置
a["b"]        # TypeError   列表不能按名字取 → list indices must be integers

d = {"a": 1}
d["a"]        # 1          字典：字符串 = 键名
d[0]          # KeyError    字典里没有 0 这个键
```

**看到 `xxx[...]` 先问两句**：`xxx` 是列表还是字典？我要的是容器还是容器里的东西？

### 常用操作：记住「改自己」还是「返回新值」

| 我想 | 写法 | 改原对象？ | 返回什么 |
|---|---|---|---|
| 末尾加一个 | `a.append(x)` | 改 | **None** |
| 指定位置插 | `a.insert(0, x)` | 改 | **None** |
| 按值删 | `a.remove(x)` | 改（找不到 → `ValueError`） | **None** |
| 按位置删 | `a.pop()` | 改 | 被删掉的那个值 |
| 排序 | `a.sort()` | 改 | **None** |
| 排序但不改原表 | `sorted(a)` | 不改 | 新列表 |
| 反转 | `a.reverse()` | 改 | **None** |
| 长度 | `len(a)` | 不改 | 数字 |
| 查字典（安全） | `d.get(k, 默认)` | 不改 | 值或默认 |
| 删字典键 | `del d[k]` / `d.pop(k)` | 改 | `pop` 返回值 |

**一句话记住**：`append` / `insert` / `remove` / `sort` / `reverse` —— **改自己，返回 `None`**。

所以永远不要写 `x = a.sort()`（x 会是 None），要写：

```python
a.sort()
print(a)        # 改完了再看
print(sorted(a))  # 或者用 sorted，原表不动
```

---

## 4. 不报错的错（最难发现）

> 报错会告诉你行号，**逻辑错什么都不说**——它安安静静跑完，交给你一个错答案。
> 这十天踩的坑，一半在这三类里。

### ① 初始值凭空写

```python
n = 0                    # ← 凭空想的 0
for x in nums:
    if x > n:
        n = x
```

- `[3, 8, 2]` → 8（对）
- `[-5, -3, -8]` → **0（错）**

**0 比所有负数都大**，循环里一次都没更新过。

**改**：`n = nums[0]` —— 从数据里取第一个当起点。

**一句话**：**初始值要从数据里来。** 凭空想的那个，迟早撞上压制它的数据。

### ② 以为变量是 A，实际是 B

```python
words = "我 爱 Python".split(" ")
words[0]        # '我'，不是 ['我']
```

不报错，但你以为它是一小段列表，实际只是一个元素。

**自检**：用它之前先 `print` 一眼。**屏幕上看到的，才是真的。**

### ③ 循环已经给了你元素，你又去取

```python
for job in job_list:
    print(job_list[0]["标题"])      # ❌ 每轮都打印第一个
```

`job` 本身就是当前元素。

**改**：`print(job["标题"])`

**要下标时才用 `enumerate`**：`for i, job in enumerate(job_list):`

### ④ 交错了东西

```python
for job in job_list:
    if job["城市"] == city:
        first = job["城市"]      # ❌ 题目要的是标题
```

问「北京的第一个岗位**标题**」，它返回 `"北京"`。不报错，但交的东西不对。

**改**：`return job["标题"]`

**自检**：动手前把「要交什么」写进注释 —— `# 出口 3：交回一个元素（标题）`

### ⑤ 「找第一个」写成了「找最后一个」

```python
first = "没有"
for job in job_list:
    if job["城市"] == city:
        first = job["标题"]      # ❌ 有两个匹配时，后一个覆盖前一个
return first
```

数据里有两个北京，它返回**第二个**的标题。

**改**：找到就 `return`，循环立刻结束：

```python
for job in job_list:
    if job["城市"] == city:
        return job["标题"]
return "没有"                     # ← 缩进在 for 外面
```

**一句话**：**「第一个」靠提前 return，「最后一个」才靠变量覆盖。**

### ⑥ 参数收了用不上的东西

```python
def titles_in(job_list, city):
    return d.get(city, [])      # ❌ job_list 一次都没用
```

`titles_in([], "北京")` 照样返回北京的数据 —— **传什么进去都一样**，因为它用的是外面的全局 `d`。

这种函数看起来有参数，其实是「假装通用」。

**自检（10 秒）**：写完函数，数一遍每个参数在函数体里出现了几次。

| 次数 | 说明 |
|---|---|
| 0 次 | 参数是多余的，或者你该用它却没用（正在偷全局） |
| 1 次以上 | 正常 |

**一句话**：**参数不是装饰。收进来不用，就是在骗读代码的人。**

### ⑦ 该做一次的事，套进了循环

```python
for k in table:
    lines.append(f"{k} | {len(table)}个岗位")    # ❌ 报告头打印了 N 遍
```

想写一行「北京 | 2个岗位」，结果每个岗位都打一遍，还把整个字典塞了进去。

**改**：这一行和循环无关，写在循环外面：

```python
lines.append(f"{city}｜{len(table)} 个岗位")
```

**自检**：`append` 之前问「这句话要出现几次」——一次就在外面写。

---

### ⑧ 读回来的每行末尾藏着 `\n`

```python
for line in f:
    if line == "第四行":      # ❌ 永远不成立
        print("找到了")
```

`line` 实际是 `"第四行\n"`，比 `"第四行"` 多一个字符。
字符串是**逐字符**比的，多一个 `\n` 就不相等。

不报错、不崩溃，只是那个 `if` 永远不进去。

**改**：`if line.strip() == "第四行":`

**自检**：读文件拿到的每一行，先 `print(repr(line))` 看一眼末尾有没有 `\n`。

---

### ⑨ 该每轮重置的容器，放在了循环外

```python
line = []                    # ❌ 循环外：所有数据堆进同一个列表
for job in jobs:
    line.append(job["标题"])
    line.append(job["城市"])
w.writerow(line)             # 只写了一次，两个岗位挤成一行
```

**改**：`line = []` 和 `w.writerow(line)` 都放进循环。

**一句话**：**要跨轮累积的（总数、计数器）放循环外；每轮用完就丢的（临时列表）放循环里。**

**自检**：写下 `xxx = []` 时问一句「这个列表装一个元素的，还是全部的」。

---

### ⑩ 改自己的方法，返回值是 `None`，却被拿去用

```python
print(scores.sort())          # None              ← D5
lines = jobs.append(job)      # None              ← D16，还把 None 存进了文件
```

**现象**：不报错。但结果莫名是 `None`，或者文件被写成一行 `null`（数据全丢）。

**原因**：`append` / `sort` / `remove` 是「就地改」——改完就结束了，不返回任何东西。

**解法**：改自己的方法**单独一行**，不要塞进 `print()` 或 `=`。

**自检**：写下 `= 某个方法()` 时问一句「它返回什么？」
`append` / `sort` / `remove` / `extend` / `insert` 一律返回 `None`。

---

### ⑪ 脚本能重复跑，数据就重复涨

**现象**：跑两次导入脚本，表里数据翻倍；跑三次三倍。**而它不报错。**

**原因**：`CREATE TABLE IF NOT EXISTS` 只防「表重复建」，**不防「数据重复插」**。

```python
CREATE TABLE IF NOT EXISTS jobs (...)   # 这句有保护
cursor.executemany("INSERT ...")        # 这句没有
```

**自检**：**这个脚本跑第二遍会怎样？** 如果答案是「会多一份」，它就不幂等。

**修法**：写之前先清（`DELETE FROM 表`），或用 `INSERT OR IGNORE` + 唯一约束。

### ⑫ ORDER BY 写的不是你想排的那一列

**现象**：要"按最高薪资降序"，写成了 `ORDER BY city DESC`，输出的顺序看着"也挺像排过"。

```sql
SELECT city, MAX(salary) FROM jobs GROUP BY city ORDER BY city DESC
-- 深圳 25000 / 杭州 14000 / 北京 18000 / 上海 12000
--                ↑ 杭州排到北京前面了，因为"杭"的码点比"北"小
```

**原因**：`ORDER BY` 只管按你写的列排，**不管你心里想排哪个**。

**自检**：写完 `ORDER BY`，读一遍——**这一列真的是我要排序的依据吗？**
最好给聚合列起别名，`ORDER BY 别名`，一眼能对上。


### 写完一段就问五句

| 问 | 查什么 |
|---|---|
| **边界**会怎样？ | 空列表、0、负数、只有一个元素 |
| 这个变量**装的是什么**？ | `print` 一下，别靠记忆 |
| `for` 给的**是元素还是下标**？ | 有没有用 `enumerate` |
| 我要交的**是哪个字段**？ | 标题？城市？还是整个字典？ |
| 要的是**第一个**还是**最后一个**？ | 第一个要提前 `return` |

**这五问不到 30 秒，能挡住上面 90% 的错。**

---

## 5. 默认就该这么写

有些参数不是「可选」，是「不写就会踩坑」。下面这张表**不用背，写的时候回来抄**。

### 开文件

```python
with open("x.txt", "r", encoding="utf-8") as f:                  # 读文本
with open("x.txt", "w", encoding="utf-8") as f:                  # 写（先清空）
with open("x.txt", "a", encoding="utf-8") as f:                  # 追加
with open("x.csv", "w", encoding="utf-8", newline="") as f:      # 写 CSV
```

| 参数 | 为什么必写 |
|---|---|
| `encoding="utf-8"` | Windows 默认 GBK，不写会乱码或 `UnicodeDecodeError` |
| `newline=""` | 写 CSV 不加，每行之间多一个空行（`\r\r\n`） |
| `"w"` | 是**清空重建**，不是覆盖。执行到 `open` 那一刻文件已经空了 |

### 读文件

```python
for line in f:          # 一行一行（推荐：天然不会多出空串）
    ...
text = f.read()         # 整个读成一串
```

**判断某行内容之前，先 `line.strip()`** —— 每行末尾藏着 `\n`。

### 写 / 读 JSON

```python
json.dump(data, f, ensure_ascii=False, indent=2)     # 数据 → 文件
data = json.load(f)                                  # 文件 → 数据
text = json.dumps(data, ensure_ascii=False)          # 数据 → 字符串
data = json.loads(text)                              # 字符串 → 数据
```

- `ensure_ascii=False` 不写，中文变 `\u6807\u9898`（数据仍正确，人看不懂）
- **s = string**：带 s 的操作字符串，不带 s 的操作文件

**JSON 不能用 `for line in f` 逐行读** —— JSON 是"一整个结构"（可能嵌套、可能只有一行），不是"一行一条"。

| 文件类型 | 读法 |
|---|---|
| 文本 / CSV（一行一条） | `for line in f` |
| **JSON（一个整体）** | **`json.load(f)`** |

### 往容器里塞东西之前，先保证容器存在

```python
# ❌ KeyError: '北京' —— rows[n] 还不存在
rows[n].append(row["标题"])

# ✅ 先建，再塞
if n not in rows:
    rows[n] = []
rows[n].append(row["标题"])
```

**和计数是同一副骨架，但只有计数能借 `get` 的默认值：**

```python
rows[n] = rows.get(n, 0) + 1      # 计数：get 自带兜底
if n not in rows: rows[n] = []    # 收集：没有兜底，必须手动建
```

### 遍历

```python
for x in items:                    # 元素
for i, x in enumerate(items):      # 下标 + 元素
for k, v in d.items():             # 键 + 值
for k in d:                        # 只有键（不是值！）
```

---

## 6. 对象和 JSON 怎么互相转

**一句话**：JSON 只认字典，你只认对象，中间必须翻译一遍。

### 存：对象 → JSON

```python
# 两种写法，从省事到讲究
json.dump([j.__dict__ for j in jobs], f)
json.dump([{"标题": j.title, "城市": j.city} for j in jobs], f)
```

| 写法 | 键名 | 代价 |
|---|---|---|
| `j.__dict__` | 变成 `title` / `city`（英文） | 读回来的代码要跟着改 |
| 手写 `{"标题": j.title}` | 保持中文 | 多写几行 |

**从「字典」改成「对象」时，选第二种。** 否则存进 JSON 的键名变了，以前存的数据就读不回来了。

### 读：JSON → 对象

```python
raw = json.load(f)          # 得到 [{"标题": ...}, {...}]
jobs = []
for d in raw:
    jobs.append(Job(d["标题"], d["城市"], d["薪资"], d["经验"]))
```

**不能写 `Job(**d)`**：中文键 `标题` 和参数名 `title` 对不上，会报 `TypeError: Job.__init__() got an unexpected keyword argument '标题'`。

`**d` 只有在「字典的键 = 参数名」时才拆得开。

### `*` 和 `**` 是什么

| 写法 | 作用 | 例子 |
|---|---|---|
| `*列表` | 拆成**位置参数** | `print(*[1, 2])` → `print(1, 2)` |
| `**字典` | 拆成**关键字参数** | `Job(**{"title": "x"})` → `Job(title="x")` |

---

## 7. 环境和工具（venv / git / PowerShell）

**代码没错，是环境在拦你。** 这一类报错的特征：**问题不在 .py 文件里**。

### `error: the following arguments are required: ENV_DIR`

**场景**：`python -m venv` 少写了文件夹名。

**`ENV_DIR` = environment directory = 环境目录。**

```powershell
python -m venv venv        # OK 补上名字
```

**顺带学一招**：命令不加参数直接跑，它会打印 `usage`（完整格式），**比搜索引擎准**。

### `无法加载文件 ...Activate.ps1，因为在此系统上禁止运行脚本`

**场景**：`.\venv\Scripts\activate` 时。

**原因**：PowerShell 默认**禁止运行任何 `.ps1` 脚本**（防恶意脚本）。

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

**为什么用 `-Scope Process`**：只影响当前窗口，关了就恢复。**「这一次放行」比「永远放行」安全。**
**不要用 `-Scope LocalMachine`**：要管理员权限，而且以后任何脚本都放行。

### 用 `|` 或 `Out-File` 写文件，结果变乱码

**场景**：`pip freeze | Out-File -Encoding utf8 requirements.txt` 之后打开是乱码。

**原因**：PowerShell 5.1 的编码行为很乱，UTF-16 和 UTF-8 会交错。

**怎么修**：用 `>` 重定向，别用 `Out-File`。

```powershell
pip freeze > requirements.txt
```

**验证**：`Get-Content requirements.txt`

### `warning: LF will be replaced by CRLF`

**不是错误，是提醒。** Windows 用 CRLF 换行，Linux 用 LF，git 会自动转换。

**完全不影响，可以忽略。**

### 中文文件名显示成 `\345\214\227`

**场景**：`git status` 里看到 `"report_\345\214\227\344\272\254.txt"`。

**文件没坏，是 git 的显示设置。**

```powershell
git config --global core.quotepath false
```

### `git : 无法将"git"项识别为 cmdlet、函数...`

**原因**：git 装了，但**没进 `PATH`**（系统的命令搜索路径）。

**怎么修**：重装 git 时勾选「Add to PATH」；或者重启终端。
**诊断**：`git --version` 报这个、`where git` 也找不到 → 就是 `PATH` 问题。

---

### `fatal: unable to access ... Connection timed out`

**现象**：`git push` 卡 5 分钟，最后报 `Connection timed out after 300043 milliseconds`。

**先分清两种，修法完全不同**：

| 错误 | 含义 |
|---|---|
| `Authentication failed` | 连上了，身份不对 |
| **`Connection timed out`** | **根本没连上**（网络层） |

**三秒诊断**：

```powershell
ping github.com
```

**看中括号里的 IP**：

- `[140.82.x.x]` → 解析正常，问题在别处
- **`[127.0.0.1]` → hosts 被改了**（加速工具干的）

**如果解析到 `127.0.0.1`：**

说明有工具（Watt Toolkit / FastGithub 之类）改了 hosts，把域名指到本地代理。
**代理开着才通，关着就超时。**

两种修法：
1. 打开那个工具的加速（Watt Toolkit → 网络加速 → 开启）
2. 或恢复 hosts（工具里有「恢复」按钮）

**为什么 ping 通却是超时**：`127.0.0.1` 永远能 ping 通（那是本机），
但它上面没有服务监听 443。**ping 通 ≠ 服务通。**

### `Everything up-to-date` —— 这不是失败

**现象**：`git push` 输出这行，看起来像"什么都没做"。

**真相**：本地和远程已经一致，**没有新提交需要推**。

**什么时候会看到**：
- 刚才已经推成功过一次，又推一次
- 或者 push 在要认证时其实已经推完，重试就显示这个

**判断成功与否看有没有 `fatal:` / `error:` 开头**，没有就是成了。

### `Your branch is ahead of 'origin/main' by N commits`

**不是错误，是提醒**：本地比远程多 N 个提交，**该 push 了**。

**它出现的时刻**：`git commit` 之后、`git push` 之前。

**配套的提示就在下一行**：`(use "git push" to publish your local commits)`。

### `fatal: unable to access ... Recv failure: Connection was reset`

**和 `Connection timed out` 的区别：**

| 错误 | 含义 | 严重程度 |
|---|---|---|
| `Connection timed out` | **根本没连上**（等 5 分钟） | 重 |
| **`Connection was reset`** | **连上了，传到一半被掐断** | 轻 |

**`Recv failure` = 接收失败**，说明握手成功了，数据也在传，只是中途连接被重置。

**处理：直接重试。** 这类错误多是网络抖动，重试 2-3 次通常就过。
`git push` 是幂等的，推失败不会损坏仓库，断点重推会接着传。

**如果连续 5 次都失败**，才考虑换 SSH 或加 `http.postBuffer`。

### `Get-Content` 读 UTF-8 文件，中文全变乱码

```
# Python 浠?鍒?SQL 鍒嗙粍缁熻
```

**不是文件坏了，是 PowerShell 默认按 GBK 读。**

```powershell
Get-Content 文件.md -Encoding utf8     # 指定编码
```

**怎么确认文件本身是好的**：用 VS Code 打开，显示正常 → 文件是 UTF-8，问题在读取方。

**和「用 `|` 或 `Out-File` 写文件变乱码」是同一个坑的两面**：一个写错，一个读错。

---

### `insertions(+)/deletions(-)` 不是文件行数

```
1 file changed, 16 insertions(+), 99 deletions(-)
```

**这是 diff 统计，不是「文件只有 16 行」。**

git 逐行比对旧版和新版，**相同的行算保留**，只把真正变化的行算增删。

所以「删 99 加 16」= 新旧版有很多相似行（表格、代码块），不是文件被砍短了。

**看现状用 `Get-Content`，别拿 `git commit` 的输出推行数。**

---

### `git mv` 一个文件失败，后面的都不执行

```powershell
git mv d12.py d13.py d15.py d16.py src/basics/    # d15.py 不存在
# fatal: bad source ... 
# → d16.py 也没被移动
```

**一条 `git mv` 里列了多个文件，只要有一个不存在，整条命令中断，后面的都不执行。**

**解法**：先用 `Move-Item` 补齐，再 `git add -A`（git 会把移动识别为 rename，历史保留）。

### pip 安装时的 Retrying / ReadTimeout 警告

装 `beautifulsoup4` 时终端出现：

```
WARNING: Retrying (Retry(total=4, ...)) after connection broken by
'ReadTimeoutError(...)': /packages/.../beautifulsoup4-4.15.0-py3-none-any.whl.metadata
```

这是 **pip 自带的重试**，不是失败。等它重试完，看到 `Successfully installed` 就说明装好了。重试 4 次仍失败，再检查网络或换清华镜像（`-i https://pypi.tuna.tsinghua.edu.cn/simple`）。

---

## 8. SQL 速查（SQLite）

### 连接与执行

```python
import sqlite3

conn = sqlite3.connect("jobs.db")     # 文件不存在会自动创建
cursor = conn.cursor()
cursor.execute("...")                  # 发一条 SQL
conn.commit()                          # 写操作必须 commit，否则可能丢
conn.close()
```

**读操作**（SELECT）不需要 `commit`；**写操作**（INSERT / DELETE / UPDATE）必须。

### 建表

```sql
CREATE TABLE IF NOT EXISTS jobs (
    id     INTEGER PRIMARY KEY,      -- 主键，自动递增
    title  TEXT,
    city   TEXT,
    salary INTEGER
)
```

类型就三种常用：`INTEGER`（整数）、`TEXT`（文字）、`REAL`（小数）。

### 插入

```sql
INSERT INTO jobs (title, city, salary) VALUES (?, ?, ?)
```

**`?` 是占位符**，实际值在 `execute` 的第二个参数里按顺序填（`executemany` 传一个列表）。

**为什么不用 f-string 拼**：值里有单引号会断；用户输入还可能注入恶意 SQL。

### 删除

```sql
DELETE FROM jobs                    -- ⚠️ 删全部
DELETE FROM jobs WHERE city = '北京'  -- 只删匹配的
```

**`DELETE` 不带 `WHERE` = 清空整张表。** 这是真实事故里最常见的一种数据丢失。

### 查询：七个子句的固定顺序

```sql
SELECT   列 / 聚合函数
FROM     表
WHERE    行条件          -- 筛行（分组前）
GROUP BY 分组列
HAVING   组条件          -- 筛组（分组后）
ORDER BY 排序列 [ASC|DESC]
LIMIT    N
```

**顺序不能乱**，写反了会报 `near "...": syntax error`。

**记忆方式**：要什么 → 从哪来 → 先筛哪些行 → 怎么分组 → 组里留哪些 → 怎么排 → 要几条。

### 执行顺序 ≠ 书写顺序（很多"奇怪报错"的根源）

**SQL 按这个顺序执行，和你写的顺序不一样：**

| 步 | 子句 | 作用 |
|---|---|---|
| 1 | `FROM` | 选表 |
| 2 | `WHERE` | 筛行（聚合还没算） |
| 3 | `GROUP BY` | 分组（聚合还没算） |
| 4 | **算聚合** | `COUNT` / `SUM` / `AVG` … |
| 5 | `HAVING` | 筛组（聚合算完了） |
| 6 | `SELECT` | 挑列、**起别名** |
| 7 | `ORDER BY` | 排序 |
| 8 | `LIMIT` | 限量 |

**一句话记住：后面的步骤能用前面的东西，前面的不能用后面的。**

于是这几个"不能用"都好解释了：

| 写法 | 结果 | 原因 |
|---|---|---|
| `WHERE COUNT(*) > 2` | ❌ `misuse of aggregate function COUNT()` | `WHERE` 第 2 步，聚合第 4 步 |
| `GROUP BY AVG(salary)` | ❌ `aggregate functions are not allowed in the GROUP BY clause` | `GROUP BY` 第 3 步，聚合第 4 步 |
| `GROUP BY 平均薪资`（**别名**） | ❌ 同上（SQLite 把别名展开成 `AVG(salary)`） | 别名第 6 步才有 |
| `ORDER BY 平均薪资 DESC` | ✅ | 第 7 步，别名已存在 |
| `HAVING COUNT(*) >= 2` | ✅ | 第 5 步，聚合已算完 |

**`GROUP BY` 只能写「原始列」或「原始列的表达式」，不能写聚合、也不能写别名。**

**注意**：MySQL 对 `GROUP BY` 用别名的宽容度和 SQLite 不一样，**换个库可能报别的错**——所以要在目标库上亲自跑一次。

**最容易记错的一个**：`AVG(salary)` **写在 `SELECT` 那一行，却第 4 步就执行完了**。第 6 步的 `SELECT` 只是"从算好的结果里挑出来"。

**别用"它在哪一行"判断执行顺序。**

---

E_ANCHOR

```sql
WHERE city = '北京'                 -- 等于（字符串用单引号！）
WHERE salary >= 15000               -- 大于等于
WHERE salary > 25000                -- 大于
WHERE city != '北京'                -- 不等于
WHERE city IN ('北京', '上海')       -- 多选一
WHERE salary BETWEEN 10000 AND 20000
WHERE title LIKE '%开发%'           -- 模糊匹配
WHERE city IS NULL                  -- 判空（不能用 = NULL）
```

### 排序与限量

```sql
ORDER BY salary DESC        -- 从大到小
ORDER BY salary ASC         -- 从小到大（不写就是 ASC）
ORDER BY salary DESC LIMIT 3   -- 前三名
```

**`ORDER BY` 后面必须跟"排哪一列"，`DESC` 只是方向，不能单独出现：**

```sql
ORDER BY salary DESC      -- ✅ 按 salary 降序
ORDER BY DESC             -- ❌ 缺列，syntax error
ORDER BY 平均薪资 DESC      -- ✅ 别名也能用（它在第 7 步执行）
```

### 分组统计：GROUP BY

```sql
SELECT city, COUNT(*) FROM jobs GROUP BY city
```

**读法**：按 city 把行分成几堆，每堆数一下。

**`COUNT(*)` 数的是"当前这一堆"，不是整张表。**

**注意**：`GROUP BY` 不保证输出顺序，要顺序必须写 `ORDER BY`。

### 按"组"筛：HAVING

```sql
SELECT city, COUNT(*) FROM jobs
GROUP BY city
HAVING COUNT(*) >= 2          -- 只留岗位数 >= 2 的城市
```

**`HAVING` 和 `WHERE` 的区别：**

| | 筛什么 | 什么时候 | 能用聚合函数吗 |
|---|---|---|---|
| `WHERE` | **行** | 分组**之前** | ❌ 不行（组还没出来） |
| `HAVING` | **组** | 分组**之后** | ✅ 可以 |

```sql
-- ❌ 报错：misuse of aggregate function COUNT()
SELECT city, COUNT(*) FROM jobs WHERE COUNT(*) >= 2 GROUP BY city
```

**一个例子看清差别**（数据：北京 15000/18000，上海 12000/10000，深圳 25000，杭州 14000）：

```sql
SELECT city, COUNT(*) FROM jobs WHERE salary >= 15000 GROUP BY city
-- → 北京 2、深圳 1        （上海两条都不够，整组没了）

SELECT city, COUNT(*) FROM jobs GROUP BY city HAVING COUNT(*) >= 2
-- → 上海 2、北京 2        （深圳只 1 条，整组被筛掉）
```

**`WHERE` 筛掉的是行，整组的行都没了，组也就没了；`HAVING` 筛掉的是组，留下的组内部完整。**

### 五个聚合函数

```sql
SELECT COUNT(*), SUM(salary), AVG(salary), MAX(salary), MIN(salary) FROM jobs
```

| 函数 | 算什么 |
|---|---|
| `COUNT(*)` | 有几行 |
| `SUM(列)` | 求和 |
| `AVG(列)` | 平均（返回小数） |
| `MAX(列)` / `MIN(列)` | 最大 / 最小 |

**它们既能单独用，也能配合 `GROUP BY` 对每组算。**

### AS 别名：给算出来的列起名

```sql
SELECT city, MAX(salary) AS 最高薪资
FROM jobs
GROUP BY city
ORDER BY 最高薪资 DESC      -- ← 直接引用别名，不用把 MAX(salary) 再抄一遍
```

**`COUNT(*)` 这类列本来没有名字，`AS` 给它起一个。** 排序和读结果都方便。

### ORDER BY 排序键别写错

```sql
-- ❌ 想按"最高薪资"排，却写了"城市名"
SELECT city, MAX(salary) FROM jobs GROUP BY city ORDER BY city DESC

-- ✅
SELECT city, MAX(salary) AS 最高 FROM jobs GROUP BY city ORDER BY 最高 DESC
```

**不报错，只是排错东西。** 中文按码点排，所以会看到"杭州排在北京市前面"这种结果。

**`ORDER BY` 后面可以放：普通列名、聚合函数、别名、第几列（`ORDER BY 2`）。**

### 中文排序按码点，不按拼音

```sql
ORDER BY city ASC
-- → 上海(19978) < 北京(21271) < 杭州(26477) < 深圳(28145)
```

**"上海"排在"北京"前面，因为"上"的 Unicode 码点比"北"小。**

**要按拼音排，SQLite 默认做不到**——要么装 ICU 扩展，要么把数据取回 Python 里排。

### AND / OR 必须加括号

```sql
-- ❌ 错：AND 优先级高于 OR，实际变成 北京 OR (上海 AND 薪资)
WHERE city = '北京' OR city = '上海' AND salary > 15000

-- ✅ 对
WHERE (city = '北京' OR city = '上海') AND salary > 15000
```

**这条不报错，只是悄悄算错。** 最容易埋雷的地方。

### 结果是什么

```python
cursor.execute("SELECT * FROM jobs")
rows = cursor.fetchall()      # 列表，每行是元组
for r in rows:
    print(r[0], r[1])         # 按位置取：id, title
```

**默认返回元组**（比字典轻）。想按名字取：

```python
conn.row_factory = sqlite3.Row
# 之后 r["title"] 可用
```

### JOIN：把两张表拼起来

```sql
SELECT jobs.title, cities.name, jobs.salary
FROM jobs
JOIN cities ON jobs.city_id = cities.id
WHERE cities.name = '北京'
```

**四行读法**：

| 行 | 作用 |
|---|---|
| `FROM jobs` | 主表 |
| `JOIN cities` | 要拼进来的表 |
| `ON jobs.city_id = cities.id` | **用什么连**（把数字翻译成名字） |
| `WHERE ...` | 拼完之后再筛 |

### 三种 JOIN：结果可能差一行

| 写法 | 结果 |
|---|---|
| `JOIN`（= `INNER JOIN`） | 只留**两边都有**的行 |
| `LEFT JOIN` | **左边全留**，右边没配上的填 `NULL` |

**例子**（5 个城市、6 条岗位，成都没有岗位）：

```sql
-- 6 行，成都消失
SELECT cities.name, jobs.title FROM cities JOIN jobs ON cities.id = jobs.city_id

-- 7 行，成都那行右边是 None
SELECT cities.name, jobs.title FROM cities LEFT JOIN jobs ON cities.id = jobs.city_id
```

### 找「没有配上的」：IS NULL

```sql
SELECT cities.name
FROM cities
LEFT JOIN jobs ON cities.id = jobs.city_id
WHERE jobs.id IS NULL          -- → ('成都',)
```

**`= NULL` 永远查不到**：

```sql
WHERE jobs.id = NULL           -- ❌ 永远不成立
```

因为 `NULL` 表示「不知道」，跟任何东西比（包括它自己）都不是 `True`。**判空只能用 `IS NULL` / `IS NOT NULL`。**

### COUNT(*) vs COUNT(列)：差在 NULL

LEFT JOIN 之后数「右边有几条」：

| 写法 | 成都（没匹配） |
|---|---|
| `COUNT(*)` | **1**（数行，那行存在） |
| `COUNT(jobs.id)` | **0**（数非 NULL 的值） |

**规则：LEFT JOIN 之后计数，用 `COUNT(右边的列)`。**

### 0 条 ≠ 出错

| 现象 | 含义 |
|---|---|
| `fetchall()` 返回 `[]` | **查询成功，没有匹配** |
| 抛异常（如 `no such table`） | **SQL 本身错了** |

### 幂等：脚本要能重复跑

```python
cursor.execute("DELETE FROM jobs")     # 先清空
cursor.executemany("INSERT ...")       # 再插入
```

**跑 1 次和跑 100 次，结果一样。** 这叫幂等（idempotent）。

**不幂等的后果**：跑两次数据翻倍，跑三次三倍，而且不报错。

### 关键字大写

```sql
SELECT * FROM jobs WHERE city = '北京' ORDER BY salary DESC
```

**SQL 不区分大小写**，但惯例是**关键字大写、自己的名字小写**。
一眼能看出哪是语法、哪是数据。

## 9. JOIN 与 NULL（D24）

### `= NULL` 永远查不到东西

```sql
-- ❌ 永远 0 行，不报错，也不提示
WHERE jobs.id = NULL

-- ✅
WHERE jobs.id IS NULL
```

`NULL` 不是「空」，是「不知道」。任何和它比较的结果都是「不知道」，不是 `True`。
**判断空只能用 `IS NULL` / `IS NOT NULL`。**

### `COUNT(*)` 把 LEFT JOIN 的空行数成 1

| 写法 | 成都（没岗位） |
|---|---|
| `COUNT(*)` | 1 ← 错 |
| `COUNT(jobs.id)` | 0 ← 对 |

`COUNT(*)` 数行；`COUNT(列)` 数「这列不是 NULL」的行。
**LEFT JOIN 之后计数，永远数右边的列。**

### INNER JOIN 会悄悄吞掉没匹配的行

`JOIN`（默认 `INNER JOIN`）只留两边都有的行。
想保留左表全部，写 `LEFT JOIN`；想找「没有」的，用 `LEFT JOIN + IS NULL`。

**这个错最危险的地方：它不报错。** 6 条变 5 条、7 条变 6 条，只有你数过才知道。

---

## 10. Pandas 清洗（D25）

### 空格不是空值

`df.isnull().sum()` 报「城市 0」，但 `unique()` 里藏着 `' '`（一个空格）。
**`isnull` 只认 `NaN`，不认空字符串、更不认纯空格。**

所以清洗第一步永远是：

```python
df["列"] = df["列"].str.strip()        # 去掉首尾空格
df = df.replace("", pd.NA)            # 空串变 NaN，否则 dropna 删不掉
```

### 默认 `dropna()` 删太多

`dropna()` 默认 `how="any"`：**只要有一列空，就删整行**。

11 行脏数据里它删了 3 行（标题空、经验空、整行全空），
**把「经验空但其他都正常」的有效数据也删了**。

分步写，每一步明确「删什么」：

```python
df.dropna(how="all")              # 只删整行都空的
df.dropna(subset=["标题"])        # 只删必需字段空的
```

**别让默认参数替你决定删什么。**

### `to_csv` 的两个参数

```python
df.to_csv("data/x.csv", index=False, encoding="utf-8-sig")
```

- `index=False` —— 不写行号列（否则 Excel 里多一列 `Unnamed: 0`）
- `encoding="utf-8-sig"` —— 带 BOM，Excel 打开不乱码（`utf-8` 会乱码）

### 行数对 ≠ 数据对

默认 `dropna()` 和分步清洗**都得到 8 行**，但默认版
**丢了运维工程师、留了重复行**。

`len()` / `shape` 只验证数量，验证不了内容。

---

## 11. SSL 证书（D25）

### `SSL: CERTIFICATE_VERIFY_FAILED`

```
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED]
certificate verify failed: unable to get local issuer certificate
```

**不是代码错。**

常见原因是**有代理 / 加速器 / VPN 在中间劫持了证书**（比如 Watt Toolkit）。

- 浏览器信 **Windows 系统证书库**
- Python 的 `requests` 信 **certifi 自带的证书库**

两套不通用，所以会出现「浏览器能开、Python 报错」。

**处理**：关掉加速器 / VPN，再跑一次。

**先分清「代码问题」和「环境问题」**——这类报错一行代码都不用改。

---


## 12. FastAPI 入门（D26）

### 最小可跑

```python
# main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "招聘数据助手", "status": "ok"}
```

```bash
uvicorn main:app --reload
```

打开 `http://127.0.0.1:8000` 看到 JSON，`http://127.0.0.1:8000/docs` 看到自动文档。

### 三个容易懵的点

**① `uvicorn main:app` 里的 `app` 是什么**

`main` 是文件名（不带 .py），`app` 是文件里那个 `app = FastAPI()` 变量。格式：**文件名:变量名**。

**② `--reload` 做了什么**

监视文件变化 → 自动关旧进程、起新进程。改完代码**不用手动重启**，刷新浏览器就行。终端会打印 `StatReload detected changes in 'main.py'. Reloading...`。

**③ `/docs` 是白送的**

FastAPI 自动生成的 Swagger 文档页，能直接点 "Try it out" 发请求，还能看到 `content-type: application/json`。

### 返回字典为什么自动变 JSON

`return {...}` 时 FastAPI 自动做两件事：
1. `json.dumps()` 序列化
2. 加 `Content-Type: application/json` 头

昨天学的 `r.json()` 能工作，靠的就是这个头。

### URL 编码

中文不能直接放 URL，要编码成 `%XX`：
- `张` → UTF-8 `E5 BC A0` → `%E5%BC%A0`
- `三` → `E4 B8 89` → `%E4%B8%89`

浏览器地址栏显示 `张三`，实际发出去是 `%E5%BC%A0%E4%B8%89`。用 `requests` 时它会自动编码（`params={"city": "北京"}`）。

### path 参数（提前知道）

```python
@app.get("/hello/{name}")
def hello(name: str):
    return {"hello": name}
```

`{name}` 是占位符，访问 `/hello/张三` 时 `name="张三"`。D27 细讲。

---

## 13. 202 快乐数的三个坑（D26）

### 坑 1：用 `for` 写「次数未知」的循环

**症状**：函数返回 `None`，或者只循环固定次数就结束。

```python
for d in str(n):          # "19" 只有 2 位 → 只转 2 圈
    n = sum(int(d) ** 2 for d in str(n))
```

**原因**：`for` 的循环次数在**开始时**就定死了（迭代对象几个元素就几次）。快乐数要「一直算到 1 或重复」，**次数未知**。

**修法**：用 `while`。

```python
while n != 1 and n not in seen:
    seen.add(n)
    n = digit_square_sum(n)
```

**判断口诀**：中文里「一直……直到……」→ `while`；「把 X 里的每个都……」→ `for`。

---

### 坑 2：同名函数互相覆盖

**症状**：写了四个版本，测的都是同一个。

```python
def is_happy(n): ...     # 版本 A
def is_happy(n): ...     # 版本 B ← 这个生效
```

**原因**：Python 里后定义的覆盖前面的，**不会报错**。

**修法**：改名 `is_happy_list` / `is_happy_set` / `is_happy_math`。

---

### 坑 3：`return` 缩进多一级，跑进了循环

**症状**：函数返回 `False`（其实是第一圈就返回了）或 `None`（压根没走到 return）。

```python
while n != 1 and n not in seen:
    seen.add(n)
    n = digit_square_sum(n)
    return n == 1          # ← 在循环里
```

**修法**：`return` 与 `while` 对齐。

```python
while n != 1 and n not in seen:
    ...
return n == 1              # ← 循环外
```

**判断信号**：**函数返回 `None` = 没走到 `return`**，先查 `return` 是不是被包进了分支/循环。

---

## 14. 类型注解与 422：不是报错，是校验器在说话（D27）

### 一句话

`salary: int` 不是注释，是**运行时校验器**。它会：拒收类型不对的输入（422）、把能转的字符串转成数字、把类型写进 `/docs` 的 Schema。

### 现象对照（D27 实测）

| 代码 | `/docs` Schema | 发 `15000`（数字） | 发 `"15000"`（字符串） |
|---|---|---|---|
| `salary: int = 0` | `"salary": 0` | 200，原样收下 | 200，自动转成 15000 |
| `salary: str` | `"salary": "string"` | 422 | 200 |

### 422 怎么读

```json
{"detail": [{"loc": ["body", "salary"], "msg": "Input should be a valid string", "type": "string_type"}]}
```

- `loc`：**哪个位置**的哪个字段错了（`body` / `query` / `path`）
- `type`：错的**类型**（`string_type` = 要字符串给成了数字）
- `msg`：给人看的一句

### 判断口诀

**422 = 请求格式不对（校验器拦住了），不是服务器坏了。** 先看 `loc` 定位字段，再看 `type` 判断错在哪一层。

---

## 15. requests + BeautifulSoup 踩坑（D28）

### 1. 拿到的页面是「精简版」——服务器按身份返回

同一个百度首页：

- `requests` 默认（不带 UA）→ **2443 字节、11 个链接**
- 带上浏览器的 `User-Agent` → **719485 字节、62 个链接**

**原因**：服务器识别出「不是浏览器」，只给爬虫版。
**解法**：加请求头：

```python
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
r = requests.get(url, headers=headers, timeout=10)
```

**判断方法**：先看长度对不对、`soup.title` 正不正常；跟浏览器里看到的不一致，就是拿到了精简版。

### 2. 编码是 ISO-8859-1，中文乱码

`r.encoding` 显示 `ISO-8859-1`（requests 按响应头猜的），但页面实际是 UTF-8。直接 `r.text` 中文会变乱码。

**解法**：

```python
r.encoding = r.apparent_encoding   # 让 requests 从内容里自己猜编码
# 或
r.encoding = "utf-8"
```

### 3. `find_all("a")` 拿到的是标签，不是文字

`a` 是 `<a>` 标签对象，要 `.text` 取文字、`.get("href")` 取链接。
`find` 只拿第一个，`find_all` 拿全部。

```python
for a in soup.find_all("a"):
    text = a.text.strip()        # 文字
    href = a.get("href")         # 链接
```

### 4. 文字里有换行，CSV 一行被撑成多行

`strip()` 只去**首尾**空白，去不掉中间换行。链接文字里带 `\n` 时，`csv.writer` 写出来的行会跨行。

**解法**：`" ".join(a.text.split())`——先按任意空白切开，再用空格粘回去。

### 5. 写 CSV 的两个参数：`encoding="utf-8-sig"` 与 `newline=""`

```python
with open("data/x.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["岗位名", "公司"])
    w.writerows(rows)
```

**`utf-8-sig` 的 `sig` 是什么？**

- `sig` = **signature（签名）**：写文件时在开头加 3 个字节 `EF BB BF`，这叫 **BOM**。
- 这 3 个字节是给 Excel 等软件看的「身份证」：告诉它「我是 UTF-8，请用 UTF-8 解码」。
- 不加 BOM 的纯 `utf-8`，Excel 打开中文会乱码；Python 自己读 `utf-8-sig` 时会自动忽略 BOM，不影响读。
- **记忆锚**：`sig` = 签名 = 开头那 3 字节；代码写 `utf-8-sig` = 「UTF-8 + 签名」。

**`newline=""` 是干什么的？**

- Python 文本模式默认会把 `\n` 翻译成系统换行（Windows 上 `\n` → `\r\n`）。
- `csv.writer` 自己已经按规范在每行末尾写 `\r\n`；再被 Python 翻译一次就变成 `\r\r\n`，结果**每行之间多一个空行**。
- `newline=""` 关掉这层翻译，让 CSV 自己管换行。
- **记忆锚**：**csv 自带换行笔，让写字的人自己来**——`newline=""` 就是「别翻译，原样写」。

**验证**：Excel 打开看中文是否正常、行与行之间有没有空行。

---

---

## 16. SQLite 与分组统计（D31）

**什么时候看**：要把 DataFrame 存进数据库、用 SQL 分组统计、或看到 `pd.read_sql` / `executemany` 不确定怎么写。

### 16.1 入库全流程（d31_sqlite.py 的骨架）

```python
import sqlite3, pandas as pd

df = pd.read_csv("data/jobs_d31_clean.csv", encoding="utf-8-sig")
conn = sqlite3.connect("data/jobs.db")          # 没有会新建
cur = conn.cursor()
cur.execute("""CREATE TABLE IF NOT EXISTS jobs (
    岗位名 TEXT, 公司 TEXT, 城市 TEXT, 薪资 TEXT,
    学历 TEXT, 招聘人数 TEXT, 薪资类型 TEXT
)""")
cur.execute("DELETE FROM jobs")                  # 重跑不重复
rows = df.values.tolist()
cur.executemany("INSERT INTO jobs VALUES (?,?,?,?,?,?,?)", rows)
conn.commit()
print(pd.read_sql("SELECT COUNT(*) AS 条数 FROM jobs", conn))
conn.close()
```

- **`df.values.tolist()`**：`df.values` 是「去掉了列名」的二维数组 → `tolist()` 变成嵌套列表，每个元素是一行 7 个值，正好对上 7 个 `?`。
- **`executemany`**：一次插多行；占位符 `?` 的个数必须 = 每行值个数，对不上会报错。
- **`commit()`**：不提交，数据只在内存连接里，关掉就没了。
- **`DELETE FROM jobs`**：脚本要能反复跑，先清空再插；`CREATE TABLE IF NOT EXISTS` 只建一次。
- **`SELECT COUNT(*)`** 是验收动作：数出来是不是 100。

### 16.2 查询的两种写法

```python
# 写法 A：cursor + fetchall → 元组列表 [('全国', 15), ('东城', 8), ...]
cur.execute("""SELECT 城市, COUNT(*) AS 岗位数 FROM jobs
               GROUP BY 城市 ORDER BY 岗位数 DESC LIMIT 10""")
for r in cur.fetchall():
    print(r)

# 写法 B：pd.read_sql → DataFrame（可继续 .head() / 排序 / 导出）
print(pd.read_sql("""SELECT 城市, COUNT(*) AS 岗位数 FROM jobs
                     GROUP BY 城市 ORDER BY 岗位数 DESC LIMIT 10""", conn))
```

- `"""上面的 SQL"""` 里的「上面的 SQL」只是**占位符**：把 SQL 原样放进三引号，不是真代码。
- 写法 A 得到元组列表，写法 B 得到表格（DataFrame）；结果一样，后续处理用 B 更方便。

### 16.3 分组统计模板

```sql
SELECT 城市, COUNT(*) AS 岗位数 FROM jobs
GROUP BY 城市 ORDER BY 岗位数 DESC LIMIT 10
```

- `GROUP BY 城市`：按城市分组；`COUNT(*)`：每组数行数；`ORDER BY 岗位数 DESC`：降序；`LIMIT 10`：取前 10。
- 本次结果：全国 15、东城 8、北京 8、长安 5、郑州 4、南明 4、静安 4、盘龙 3…
- **注意**：`全国`、`东城`（属北京）、`静安`、`长安`、`盘龙` 等不是标准城市名——分组前要统一口径（D33 要处理）。

---

## 17. Pandas 清洗与条件赋值（D31）

**什么时候看**：补缺失值、按条件改一列、输出 CSV、或者 `fillna` / `str.contains` / `df.loc` 写不顺手。

### 17.1 新增一列 + 条件覆盖（分三段）

```python
df["薪资类型"] = "月薪"                                      # 1. 先铺默认
df.loc[df["薪资"].str.contains("元/天"), "薪资类型"] = "日薪"  # 2. 含「元/天」= 日薪
df.loc[df["薪资"] == "面议", "薪资类型"] = "面议"             # 3. 面议单独标
```

- 顺序：先默认、后覆盖；写反了（先标面议再铺默认）会把标记盖掉。
- `df.loc[条件, "列名"] = 值` = 只改**满足条件的行**；`df["列名"]` 整体赋值会改整列。
- 先 `df["薪资"] = df["薪资"].fillna("面议")` 再做类型判断，否则空值含不进「面议」。
- 结果核对：`df["薪资类型"].value_counts()` → 月薪 92 / 面议 6 / 日薪 2。

### 17.2 输出 CSV 与对齐

```python
df.to_csv("data/jobs_d31_clean.csv", index=False, encoding="utf-8-sig")
```

- `index=False`：不写行号列；`utf-8-sig`：带 BOM，Excel 打开中文不乱码。
- **别覆盖旧产物**：写之前先 `ls data/` 确认；D31 把 `jobs_clean.csv`（D25 产物 5 列）覆盖了，靠 `git checkout -- data/jobs_clean.csv` 才恢复——新产物起新名 `jobs_d31_clean.csv`。
- 表格显示不齐时：

  ```python
  pd.set_option("display.unicode.east_asian_width", True)
  pd.set_option("display.unicode.ambiguous_as_wide", True)
  pd.set_option("display.width", 200)
  ```

### 17.3 逻辑：「全部」用 all，「存在」用 any

```python
return all(v == 0 for v in rows.values())   # 全部为 0 → 异位词
```

- 写反成 `if v == 0: return True` 会把「有一个 0」（`{'a':0,'b':-1}`）当「全部为 0」→ 误判。
- `any([...])`：有一个 True 就 True；`all([...])`：全 True 才 True；空：`all([])`=True、`any([])`=False。

---

## 18. FastAPI 接 SQLite 与参数化查询（D32）

### 18.1 一条查询的完整链路

```python
conn = sqlite3.connect("data/jobs.db")
conn.row_factory = sqlite3.Row          # 让行能按列名取值
cur = conn.cursor()
cur.execute("SELECT * FROM jobs LIMIT 3")
rows = cur.fetchall()                   # [<sqlite3.Row>, ...]
print([dict(r) for r in rows])          # Row → 普通字典（才能给 JSON 用）
```

- `row_factory = sqlite3.Row` 之前，行是元组；之后可以 `r["岗位名"]`。
- **`dict(r)` 不能省**：`sqlite3.Row` 不是 JSON 可序列化类型，FastAPI 的 `jsonable_encoder` 处理不了，直接 return 会 500。

### 18.2 参数化查询：`?` 占位符 + 元组传值

```python
cur.execute("SELECT * FROM jobs WHERE 城市 = ?", ("北京",))
```

- `?` 是**占位符**，`("北京",)` 是值；数据库驱动把「值」安全地绑进去。
- **为什么不用 f-string**：

  ```python
  cur.execute(f"SELECT * FROM jobs WHERE 城市 = '{city}'")   # ❌ 危险
  ```

  `city = "北京' OR '1'='1"` → SQL 被篡改（**SQL 注入**）。参数化不是「SQL 不支持 f-string」，是「拼字符串把数据当成了代码」。
- 元组里只有一个值也要逗号：`("北京",)`（`("北京")` 只是字符串）。

### 18.3 全表 vs 过滤：`if city:` 的作用

```python
if city:
    cur.execute("SELECT * FROM jobs WHERE 城市 = ?", (city,))
else:
    cur.execute("SELECT * FROM jobs")
```

- 如果只留 `WHERE 城市 = ?`：
  - `city="北京"` → 8 条 ✔
  - `city=""` → 查「城市 = 空串」→ **0 条**（不是 100 条）
- 所以 `if city:` 不是「防混」，而是「**没指定 → 走全表**」。

### 18.4 接口返回结构

```python
@app.get("/jobs")
def list_jobs(city: str = ""):
    jobs = get_jobs(city)
    return {"count": len(jobs), "jobs": jobs}
```

- 返回 `{"count": 100, "jobs": [...]}`；`/jobs?city=北京` → 8。
- FastAPI 返回中文正常（Starlette `JSONResponse` 默认 `ensure_ascii=False`）；自己 `json.dumps` 才要加 `ensure_ascii=False`。
- 空结果：`/jobs?city=不存在` → `{"count": 0, "jobs": []}`，不报错。

### 18.5 接口自测清单（5 项）

| # | 测什么 | 例子 |
|---|---|---|
| 1 | 默认（不传参数） | `/jobs` → 100 条 |
| 2 | 过滤命中 | `/jobs?city=北京` → 8 条 |
| 3 | 过滤不命中 | `/jobs?city=不存在` → 0 条 |
| 4 | 空值参数 | `/jobs?city=` → 100 条 |
| 5 | 中文正常 | 返回里是「北京」不是 `\u5317\u4eac` |

## 19. DeepSeek API 与 openai SDK（D33）

### 19.1 第一次调用最小代码

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],   # 从环境变量读，不进代码
    base_url="https://api.deepseek.com",      # 换服务器：openai 格式兼容 DeepSeek
)
resp = client.chat.completions.create(
    model="deepseek-chat",                    # DeepSeek 对话模型（返回可能显示 deepseek-flash 别名）
    messages=[{"role": "user", "content": "用一句话介绍你自己"}],
)
print(resp.choices[0].message.content)
```

### 19.2 `resp` 的结构

```
resp
├─ choices            # 候选回答列表
│   └─ [0].message    # 消息对象：role=assistant, content=文字
├─ model              # 实际模型（如 deepseek-flash）
└─ usage              # prompt_tokens / completion_tokens / total_tokens
```

### 19.3 环境变量：setx 三段式

```powershell
setx DEEPSEEK_API_KEY "sk-xxxx"     # 三段！变量名 + 值（引号里就是值，别带占位符）
```

- 写进注册表 `HKCU\Environment`（用户级），**新开终端**才生效；不用激活 venv。
- 验证：PowerShell `echo $env:DEEPSEEK_API_KEY`（只看前几位+长度）；cmd `echo %DEEPSEEK_API_KEY%`。
- 环境变量 vs venv：环境变量=用户级/所有程序；venv=项目级（pip 装哪、python 用哪个）。

### 19.4 常见报错

| 现象 | 原因 | 解法 |
|---|---|---|
| `KeyError: 'DEEPSEEK_API_KEY'` | 终端是 setx 之前开的 | 重开终端 / 重启 VS Code |
| `401 Authentication Fails` | Key 错/被删/复制多空格 | 核对环境变量；平台重建 Key |
| `402 / Insufficient Balance` | 余额不足 | 平台充值或换免费额度（硅基流动） |
| `404 / 400 model` | 模型名写错 | `deepseek-chat` / `deepseek-reasoner` |
| 返回 `\u5317\u4eac` 之类 | 自己 json.dumps 了 | 打印 `message.content` 直接用 |

### 19.5 Key 安全

- **Key 是密码**：不进代码、不进 git、不进截图/聊天；泄露立刻去平台删除重建。
- 代码里只出现 `os.environ["DEEPSEEK_API_KEY"]`。
- `base_url` 是 DeepSeek 的 `https://api.deepseek.com`（openai SDK 默认打 OpenAI）。

---

## 20. 大模型 API 参数与流式（D34）

### 20.1 `system` 消息：工作说明书，不是寒暄

- `messages` 的 `role` 三种：`system`（人设/规则/长度/格式）、`user`（用户）、`assistant`（模型历史回复）。
- 不写 system：模型按默认风格回答——问概念常给 400 字 Markdown 长文（标题 + 代码块 + 示例）。
- 写 system「你是一个严格的 Python 老师，回答必须控制在两句话内。」：同样问题变 2 句。
- **想控制回复的「形状」（长度/风格/格式/角色），先改 system。**

### 20.2 `temperature`：采样随机性旋钮

- 模型每一步从「下一个词的概率分布」里采样；temperature 高 → 分布更平（冷门词有机会，表达多样）；低 → 更尖（总选高概率词，稳、可复现）。
- 实验：`for t in (0, 1)` 各 3 次「用一句话形容秋天」→ t=0 三句句式几乎一样；t=1 三句意象/结构都不同。
- `0` 也不是 100% 确定：服务端并行/浮点顺序仍可能带来细微差别。
- 建议：代码/JSON/事实问答 0–0.3；日常问答/一般写作 0.8–1.2（默认 1）；起名/头脑风暴/创意 1.2–1.5。

### 20.3 `max_tokens` 与 token

- **单位是 token，不是字符**：中文约 1 汉字 ≈ 1 token 上下；英文 1 词 ≈ 1 token+；符号/数字/换行也各算。
- 实验：`max_tokens` 20/50/200 问「用一段话介绍杭州」→ 20 截在「中国七大名」，50 截在「湖光山色与城市」，200 完整。
- 精确数看 `usage`：`prompt_tokens` / `completion_tokens` / `total_tokens`。
- 用途：控成本、控长度、固定输出预算；配合 system 里的「两句话内」更稳。

### 20.4 `finish_reason`：为什么停的

| 值 | 意思 | 怎么处理 |
|---|---|---|
| `stop` | 模型自己说完了（或碰到停止词） | 正常 |
| `length` | 撞到 `max_tokens` 被截断 | 不够就调大 / 检查是否要重试 |
| `content_filter` | 被内容安全拦了 | 换说法 |
| `tool_calls` | 要调工具（以后学） | — |

- 生产代码里看到 `finish_reason == "length"` 要警惕：回复是半截的。

### 20.5 `stream=True`：流式输出

```python
stream = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": "用一段话介绍一下杭州"}],
    stream=True,
)
for chunk in stream:
    piece = chunk.choices[0].delta.content   # 增量文字（可能为空）
    if piece:
        print(piece, end="", flush=True)
```

- `stream` 返回**迭代器**，逐块（chunk）返回；`chunk.choices[0].delta.content` 是增量（约 1–3 字，可能空）。
- 最后一块：`delta.content == ''`、`finish_reason == 'stop'`、带 `usage`（如 completion 116 / prompt 9 / total 125）。
- 所有 `piece` 拼起来 = 普通模式 `resp.choices[0].message.content`。
- 适合「打字机」体验/长回答边生成边显示；要完整结果、要 JSON 解析时用普通模式。

---

---

## 21. 多轮对话与历史列表（D35）

### 21.1 它为什么会「忘事」

模型本身**没有记忆**：每次请求都是独立的，它只能看到这次 `messages` 里传了什么。
所以「它不记得上一轮」= 你这次没把上一轮发过去。**「记住」= 每次把完整历史一起发。**

### 21.2 `messages` 是「逐条追加」的对话记录

```python
history = []                                    # 放循环外面，不要每轮清空
history.append({"role": "user", "content": "我叫小明，我在学 Python"})
...
history.append({"role": "assistant", "content": 回复})
```

- `role` 三种：`system`（人设/规则）、`user`（用户）、`assistant`（模型）。
- 历史里 **user 和 assistant 要成对**；只记 user 不记 assistant，它会「不记得自己说过什么」。
- 每轮请求把 `messages=history` **整个列表**发过去（不是只发最新一条）。

### 21.3 命令行多轮对话四件套（`d35_chat.py`）

```python
history = []
while True:
    问题 = input("你：")
    if 问题 in ("exit", "quit"):        # 退出词
        break
    history.append({"role": "user", "content": 问题})
    resp = client.chat.completions.create(
        model="deepseek-chat",
        messages=history,
    )
    回复 = resp.choices[0].message.content
    print("AI：", 回复)
    history.append({"role": "assistant", "content": 回复})
```

- `history = []` 放循环**外**；退出词写在 `create` 之前，避免浪费一次请求。
- 两个 `append`：**先 user 再发请求**，拿到回复后 append **assistant**。
- 验收：第 1 轮说「我叫小明，我在学 Python」，第 5 轮问「我在学什么？」→ 答「你在学 Python 呀！」并复述第 1 轮原话。

### 21.4 最小对比实验（`d35_memory_test.py`）

| 请求 | 做法 | 结果 |
|---|---|---|
| ① | 发「我叫小明，我在学 Python」 | 正常回复 |
| ② | **不带历史**，只发「我叫什么名字？」 | 「我不知道你的名字呢……你也没有告诉过我。」 |
| ③ | **带上历史**（第 1 轮 user + 第 1 轮 assistant 回复 + 新问题） | 「你好**小明**呀！」 |

**结论**：同一句问题，带不带历史答案完全不同——「记忆」只是「把历史带上」。

### 21.5 常见症状与排查

| 症状 | 原因 |
|---|---|
| 聊两句就忘 | 没把 `messages=history` 整个发过去，只发了最新一条 |
| 只记得我说过的、不记得它自己说的 | 历史里没 append `assistant` 回复 |
| 越聊越慢 / token 一直涨 | 每轮都带完整历史，正常（长对话可裁剪最早几条） |
| 第 1 轮就不对 | 历史空、`role` 写错、或 `history` 每轮被清空 |

### 21.6 顺手：`...` 是 Python 的对象 `Ellipsis`

骨架里 `print("回复2：", ...)` 会打出 `Ellipsis`——`...` 不是「空着」，是一个真实对象（占位/空函数常用）。骨架里的 `...` 必须换成真实表达式。

---

## 22. JSON 输出校验与自修复（D36）

### 22.1 两层校验：`json.loads` 只保语法

`json.loads` 通过 ≠ 数据对——还要校验 **字段集合 / 类型 / 不多不少**：

```python
REQUIRED = {"city": str, "min_salary": int, "keyword": str}

def validate(data):
    problems = []
    for k, t in REQUIRED.items():
        if k not in data:
            problems.append(f"缺少字段 {k}")
        elif not isinstance(data[k], t):
            problems.append(f"字段 {k} 类型错误")
    extra = set(data) - set(REQUIRED)
    if extra:
        problems.append(f"多出字段：{sorted(extra)}")
    return problems
```

### 22.2 `JSONDecodeError: Expecting value: line 1 column 1 (char 0)`

= 第一个字符不是合法 JSON 开头。最常见：模型输出被 ` ```json ` 包住（第一个字符是反引号）。兜底：让模型「只输出 JSON 本体，不要 markdown 代码块」。

### 22.3 `KeyError: 'city'`——键名看着一样，实际不是同一串

`json.loads` 后先核对键：`[repr(k) for k in data]`、`[hex(ord(c)) for c in list(data.keys())[0]]`。常见源头：system prompt 里字段名打错（模型会照抄 prompt 的 key）。

### 22.4 `NameError: name 'e' is not defined` / `name 'validate' is not defined`

- `except json.JSONDecodeError as e:` 的 `e` 只在该 except 块内有效；把错误统一进一个 `error` 变量再复用。
- `validate` 要先定义（放在 for 循环之前）再调用。

### 22.5 自修复循环：把「原始输出 + 错误 + 字段要求」发回去

```python
for attempt in range(3):
    raw = ask(messages)
    error = None
    try:
        data = json.loads(raw)
        problems = validate(data)
        if not problems:
            break
        error = "字段校验失败：" + "；".join(problems)
    except json.JSONDecodeError as e:
        error = f"json 解析失败：{e}"
    messages.append({"role": "assistant", "content": raw})
    messages.append({"role": "user", "content": f"你上次的输出有问题：{error}。请只输出一个 JSON 对象本体，包含且仅包含字段：city（字符串）、min_salary（整数）、keyword（字符串），不要任何解释、不要 markdown 代码块。"})
```

### 22.6 约束层级（实测）

few-shot 示例 > 字段说明 > 「只输出 JSON」这句话。删掉其中一层不一定立刻失败（temperature 默认 1，输出有随机性）；**约束不足时格式会摇摆**（纯 JSON / ```json 包裹），所以代码必须防御。

---

## 23. 栈 / 链表 / 树 与指针速查（D37）

### 23.1 有效的括号（栈）

`pairs = {")": "(", "]": "[", "}": "{"}`；左括号入栈；右括号：栈空 → False、栈顶不配 → False、配则 `pop`；结尾 `return not stack`。**多选判断用 `in`**（`ch in "([{"`），别写 `ch == "(" or "[" or "{"`（`"["` 恒真）。

### 23.2 环形链表（快慢指针）

```python
slow = fast = head
while fast and fast.next:     # 两个都要：fast 为 None / fast.next 为 None 都不能再走 2 步
    slow = slow.next
    fast = fast.next.next
    if slow is fast:
        return True
return False
```

### 23.3 二叉树最大深度（递归）

```python
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

树深 = 根 1 层 + 左右子树更深的那边（**不是** `1 + 左 + 右`，那是节点数）。

### 23.4 对象打印：`__repr__` 与层序数组

`print(root)` 默认 `<__main__.TreeNode object at 0x...>`；加 `__repr__` 显示 `TreeNode(3)`；看整棵树用 `level_order(root)`（BFS 层序、`None` 占位、去尾部 `None`）。

---

## 24. 命令行工具与链表双指针（D38）

### 24.1 异常分类（DeepSeek / openai SDK）

| 情况 | 异常类 | status_code | 消息 |
|---|---|---|---|
| Key 错 | `AuthenticationError` | 401 | `Authentication Fails, Your api key: ***rong is invalid` |
| 断网/超时 | `APIConnectionError` | `None` | `Connection error.` |
| 余额不足 | `APIStatusError` | 402 | （预留；`e.status_code == 402`） |
| 其他 | `Exception` | — | 兜底打印 |

```python
from openai import AuthenticationError, APIConnectionError, APIStatusError

try:
    resp = client.chat.completions.create(model="deepseek-chat", messages=history)
except AuthenticationError:
    print("❌ Key 无效或已删除，检查环境变量 DEEPSEEK_API_KEY")
    history.pop(); continue
except APIConnectionError:
    print("❌ 网络连不上或超时，检查网络后重试")
    history.pop(); continue
except APIStatusError as e:
    if e.status_code == 402:
        print("❌ 账户余额不足，去平台充值")
    else:
        print("❌ 接口返回错误：", e.status_code, str(e)[:120])
    history.pop(); continue
except Exception as e:
    print("❌ 其他错误：", type(e).__name__, str(e)[:120])
    history.pop(); continue
```

观察阶段用：`print(type(e).__name__, getattr(e, "status_code", None), str(e)[:200])`（`getattr` 防 AttributeError）。

### 24.2 命令要在 append 之前判断

`/clear`、`/exit` 必须在 `history.append({"role": "user", ...})` **之前**分支，否则命令本身会被当成用户消息发给模型。

### 24.3 失败时 `history.pop()`

请求失败后要 `history.pop()` 撤掉刚才 append 的 user 消息，否则历史里会出现「两条 user 连续、没有回答」。

### 24.4 `SyntaxError: invalid syntax. Perhaps you forgot a comma?`

括号里换行写参数，**中间项末尾必须有逗号**。注释掉上一行 `api_key=os.environ[...],` 时把行尾逗号一起注释了 → 下一行 `api_key="sk-wrong"` 缺逗号。修：`api_key="sk-wrong",`。

### 24.5 链表双指针速查

```python
# 160 相交链表：换头走
p, q = headA, headB
while p is not q:
    p = p.next if p else headB
    q = q.next if q else headA
return p

# 206 反转链表：prev / cur / nxt
prev, cur = None, head
while cur:
    nxt = cur.next
    cur.next = prev
    prev = cur
    cur = nxt
return prev
```

### 24.6 提示工程六策略（对应本周）

① 写清指令（D36 字段清单）② 提供参考文本（未用）③ 拆复杂任务（未用）④ 给思考时间（未用）⑤ 外部工具（D36 校验）⑥ 系统测试（D36 validate 自修复）。已用 4 条，剩 2 条留给 W7 项目。

---

## 25. 命令式工具：/summary、/translate、/role（D39）

### 25.1 命令匹配：`==` 只匹配「只有命令」

```python
if question == "/translate" or question.startswith("/translate "):
    text = question[len("/translate"):].strip()
```

- `==`：只输 `/translate`（无参数）时命中 → 提示用法；
- `startswith("/translate ")`：带参数时命中；**末尾空格别丢**，否则 `/translates` 也会被当命令；
- 取参：`question[len("/translate"):].strip()` 或 `question.split(" ", 1)[1]`。

### 25.2 /summary：临时 messages，不改 history

```python
msgs = [{"role": "system", "content": "你是总结助手，把对话压缩成 3–5 条要点。"}] + history + [
    {"role": "user", "content": "请总结上面的对话。"}]
resp = client.chat.completions.create(model="deepseek-chat", messages=msgs)
```

总结完 **不 append**；否则总结本身会被当对话内容，越聊越乱。空 history 先提示「还没有对话可总结」。

### 25.3 /translate：独立 system，不带历史

```python
msgs = [
    {"role": "system", "content": "你是翻译助手。把用户输入翻译成英文，只输出译文，不要解释。"},
    {"role": "user", "content": text},
]
```

翻译与聊天无关 → 不带 history、不 append；空参数打印「用法：/translate 要翻译的文字」。

### 25.4 /role：system 叠加 + /clear 不清人设

```python
role_prompt = ""      # 循环外；/role 设定、/role 默认 清空
...
msgs = ([{"role": "system", "content": role_prompt}] if role_prompt else []) + history
```

- `/clear` 只清 history，**不清 role_prompt**（清完仍是历史老师）；
- 恢复默认：`/role 默认`（或 reset）→ `role_prompt = ""`；无参数 `/role` 保持「用法提示」。

### 25.5 /role 后仍自称 DeepSeek —— system 是软约束

system prompt 是「人设层」，底层身份来自训练；想完全扮演，system 要加「不要提你是 DeepSeek 或大模型，只以角色身份回答」。

### 25.6 大模型 vs 普通程序（W6 复盘对照表）

| 维度 | 普通程序 | 大模型 |
|---|---|---|
| 同输入同输出 | 确定性：一样 | 概率采样：可能不同（temperature 调） |
| 记忆 | 变量/文件/数据库 | 本身无状态；每次把 history 传进去 |
| 关掉重开 | 数据还在（如果存了） | 不记得（history 在内存） |
| 功能切换 | 改代码/写分支 | 同一模型 + 不同 system prompt（指令即程序） |
| 可靠性 | 逻辑正确就稳 | 会幻觉；要校验/兜底/降温度/给资料 |

---

## 26. Gradio 入门：Interface 与 ChatInterface（D40）

### 26.1 装包与运行

```powershell
pip install gradio          # venv 里装（慢就加清华源 -i https://pypi.tuna.tsinghua.edu.cn/simple）
python -c "import gradio; print(gradio.__version__)"   # 6.34.0
python src/basics/d40_gradio.py                        # 终端打印 http://127.0.0.1:7860
```

- 浏览器没自动弹 → 手动复制终端地址；
- 7860 被占用 → 关旧进程或 `launch(server_port=...)`；
- `share=True` 可临时生成公网链接（W7 后半用 Hugging Face Space 部署）。

### 26.2 `gr.Interface` 四件套 + 常见错

```python
import gradio as gr

def reverse_string(s):
    return s[::-1]

demo = gr.Interface(fn=reverse_string, inputs="text", outputs="text")
demo.launch()
```

- `gr.Interface(...)` 要赋值给 `demo`，否则 `demo.launch()` → `NameError: name 'demo' is not defined`；
- 输入框/输出框的标签来自函数参数名与默认名（如 `s`、`output`）；可加 `title=`、`description=`。

### 26.3 `str` 不可变：`TypeError: 'str' object does not support item assignment`

```python
s[left], s[right] = s[right], s[left]   # ✘ str 不支持
s[:] = s[::-1]                           # ✘ 切片赋值也不支持
return s[::-1]                           # ✔ 新建倒序串
```

`list`/`dict` 可原地改；`str`/`tuple` 不行。344 题的原地交换只适用于 `list`。

### 26.4 `gr.ChatInterface`：fn(message, history)

```python
def chat(message, history):
    print("history =", history)   # 先看真实结构，别凭文档
    return "你说的是：" + message

demo = gr.ChatInterface(fn=chat)
demo.launch()
```

gradio 6.34 的 `history` 是**内容块列表**（不是 openai 的 str content）：

```python
[{'role': 'user', 'metadata': None, 'content': [{'text': '你好', 'type': 'text'}], 'options': None},
 {'role': 'assistant', 'metadata': None, 'content': [{'text': '你说的是：你好', 'type': 'text'}], 'options': None}]
```

接 openai API 前要转换：

```python
def to_messages(history):
    msgs = []
    for item in history:
        content = item["content"]
        text = "".join(p.get("text", "") for p in content if isinstance(p, dict)) if isinstance(content, list) else str(content)
        msgs.append({"role": item["role"], "content": text})
    return msgs
```

### 26.5 文档 ≠ 实际版本

docstring 说 content 可以是 `str`，实际打印是 list of parts。**以实际 print 为准**（先猜后跑的好例子）。

---

## 27. Gradio 接大模型 API：报错与常见坑（D41）

### 27.1 应用四段式

配置（client + Key 检查）→ `to_messages` → `chat` 生成器 → 界面。哪段出错就先 print 哪段的输出。

```python
def to_messages(history):
    msgs = []
    for item in history:
        content = item["content"]
        if isinstance(content, list):
            text = "".join(p.get("text", "") for p in content if isinstance(p, dict))
        else:
            text = str(content)
        msgs.append({"role": item["role"], "content": text})
    return msgs
```

### 27.2 常见报错

| 现象 | 原因 | 解法 |
|---|---|---|
| `KeyError: 'sk-wrong'` 启动就崩 | 把 key 值写进 `os.environ["..."]` 当变量名 | 测 401 用 `api_key="sk-wrong"` 直接字符串 |
| 页面没标题/免责/清空按钮 | `demo` 定义多次，`launch()` 在最后那个之前 | 只留一套，`launch()` 放最后 |
| 清空后模型还记得 | 只清聊天框，`chatbot_state` 还在 | `clear_btn.click(lambda: [], None, demo.chatbot_value)` |
| 界面一直转圈/卡住 | 终端有报错（Key/网络/余额） | 看终端；`chat` 里 `try/except` 返回提示 |
| 401 界面红字 | `AuthenticationError` 没接住 | `except AuthenticationError: yield "（Key 无效…）"` |
| 断网界面卡 | `APIConnectionError` 没接住 | `except APIConnectionError: yield "（网络连不上…）"` |

### 27.3 启动检查（Key 缺失时给人话）

```python
key = os.environ.get("DEEPSEEK_API_KEY")
if not key:
    raise SystemExit("没有找到环境变量 DEEPSEEK_API_KEY：先 setx DEEPSEEK_API_KEY \"sk-...\"，再重开终端")
```

### 27.4 云上部署注意（D42 起）

本地 Key 在环境变量里；Hugging Face Space 要在 **Settings → Secrets** 里配 `DEEPSEEK_API_KEY`（不要提交到仓库）。

---

## 28. 部署上线：HF 418、Streamlit Cloud 与 Secrets（D42）

### 28.1 Hugging Face 注册/登录 418

- **症状**：注册页 `418 Something went wrong`；登录后收到 new login 邮件但页面未登录；换 Outlook / 163 邮箱无效；手机流量打不开。
- **判断**：换邮箱/换网络都无效 → 网络出口被 HF 风控/拦截（邮件里 Location: Germany 是出口 IP 定位，不是盗号）。
- **处理**：换平台（Streamlit Community Cloud，GitHub 登录，开加速器可用）。

### 28.2 Streamlit Community Cloud 部署

- 入口：`https://share.streamlit.io` → Sign in with GitHub → 授权 → **Create app**。
- 填：**Repository** `Zovoego/job-assistant`、**Branch** `main`、**Main file path** `app.py`（不要用默认的 master / streamlit_app.py）。
- 应用地址：`https://<名字>-<随机串>.streamlit.app`（App URL 可填自定义前缀）。

### 28.3 Secrets（TOML）

- 位置：应用右上角 `⋮` → **Settings → Secrets**。
- 内容（整段替换示例占位符）：
```toml
DEEPSEEK_API_KEY = "sk-你的key"
```
- Save 后约 1 分钟自动重启；红字「没有配置 DEEPSEEK_API_KEY」= Secrets 没读到。
- 代码里 `st.secrets["DEEPSEEK_API_KEY"]` 读，本地回退 `os.environ.get(...)`。

### 28.4 Streamlit 版三件套

- `app.py`（`st.chat_*` + `session_state`）、`requirements.txt`（`streamlit` + `openai==3.70.0`）放仓库根目录。
- 根目录旧 `requirements.txt` 是 UTF-16 且只有 pandas/requests → 不要复用。

### 28.5 本地验证

- `streamlit run app.py --server.headless true --server.port 8502` → `curl http://127.0.0.1:8502/_stcore/health` 返回 200。

## 29. 部署到 ModelScope 创空间（D43）

### 29.1 为什么是 ModelScope

- HF：国内注册/登录 418（网络层）；Streamlit Cloud：查看者需登录（匿名 303→404）；ModelScope 创空间：国内直连、公开链接免登录、支持 Gradio、免费 CPU。

### 29.2 创建创空间

- modelscope.cn → 创空间 → 我要创建：英文名 `job-assistant`、中文名、公开、License 默认、描述、**随机封面（必填）** → 创建。
- 创建后在「空间文件」上传三件套；「部署设置」：框架 **Gradio**（默认 6.29.1）、云资源 **免费 CPU（2v/8G）**、镜像默认、OAuth 关闭。
- 密文变量：+ 添加密文变量 → `DEEPSEEK_API_KEY` = `sk-...` → 确认并部署。

### 29.3 文件与依赖

- `app.py`（`os.environ.get("DEEPSEEK_API_KEY")` 启动检查）、`requirements.txt`（`gradio==6.34.0`、`openai==3.70.0`）、`README.md`（不要 HF frontmatter）。
- 上传建议用 `E:\PythonStudy\deploy_modelscope\` 的干净三件套。

### 29.4 平台版本 vs 本地

- 平台 Gradio 6.29.1 / 本地 6.34.0：`ChatInterface`、`Chatbot(buttons=...)`、`chatbot_value`、生成器 `fn` 均兼容，一次部署成功。

### 29.5 验收

- 状态「运行中」→ 无痕窗口/手机流量打开 `https://www.modelscope.cn/studios/Zovoego/job-assistant` → 能对话、2 轮记忆、正在思考…、清空、标题+免责。

## 怎么用这本手册

1. **报错时** → 先看「0 急救区」，对不上再看「1 速查表」，还不行才翻「2 详解」。**别从头读。**
2. **当天结束** → 去 `journal.md` 最上面加一条（四行，5 分钟）。
3. **每周日** → 打开 `journal.md`，先看两个 TOP 5，再勾这周的复查框。
4. **查某个容器怎么用** → 「3 容器速查」。

---

## 30. 部署更新与审查：上传层级、0.0.0.0 与流式 delta（D46）

### 30.1 「重新上传」的三种坑

- 点「选择文件」→ 浏览器弹「选择此文件夹」：**只显示目录**（`deploy` 里只看到 `__pycache__`），不是没权限。
- 拖整个 `deploy` 文件夹 → 传成 `deploy/app.py` 子目录，根目录 `app.py` 不变（或根目录被清 → 构建失败）。
- 正解：拖**三个文件**到上传区；传完看「空间内容」：根目录 `app.py` / `requirements.txt` / `README.md`，无 `deploy/` 目录。

### 30.2 `0.0.0.0` 是绑定地址，不是浏览器地址

- 本地：`demo.launch(server_name="0.0.0.0", server_port=7860)` 之后，浏览器开 `127.0.0.1:7860`（或 `localhost:7860`）；开 `0.0.0.0:7860` 在 Windows 报 `ERR_ADDRESS_INVALID (-108)`。
- 线上容器：绑 `0.0.0.0` 才对（外部流量进入）。

### 30.3 流式 chunk 用 `delta` 不是 `message`

```python
for chunk in resp:                        # stream=True 时 resp 是迭代器
    piece = chunk.choices[0].delta.content or ""
    buf += piece
    yield buf
```
- 非流式才是 `resp.choices[0].message.content`；审查建议里把流式写成 `.message.content` 是错的。
- try 必须包住**迭代过程**（异常可能中途发生）。

### 30.4 对外文案脱敏 + 内部日志

- 对外统一：「服务暂时不可用」「网络有点慢或暂时不可用」「服务暂时繁忙」「出错了」——不暴露 Key 名、余额、平台充值。
- 内部：`print(f"内部错误：{type(e).__name__} {e}")` 只进日志；`except APIStatusError` 每个分支都必须 yield，非 402 分支漏 yield 会把错误吞掉（界面卡「正在思考…」）。

### 30.5 给公开应用加"护栏"

- `len(message) > 500` 限长；`history[-10:]` 截断历史；`temperature=0.7 / max_tokens=800 / timeout=30`；`concurrency_limit=2`。

## 31. RAG 与向量检索：BOM、embedding 与 chromadb 自定义（D47–D48）

### 31.1 CSV 表头 BOM → KeyError '岗位名'

`utf-8-sig` 写的 CSV 用 `encoding="utf-8"` 读 → 第一个列名带 `\ufeff`，`d['岗位名']` 取不到。**读也用 `utf-8-sig`**（或 `header[0].lstrip("\ufeff")`）。

### 31.2 embedding 调用（SiliconFlow bge-m3）

```python
import os
from openai import OpenAI

client = OpenAI(api_key=os.environ["SILICONFLOW_API_KEY"], base_url="https://api.siliconflow.cn/v1")
resp = client.embeddings.create(model="BAAI/bge-m3", input=texts)   # input 传 list 省调用
vecs = [d.embedding for d in resp.data]                             # 1024 维
```

SiliconFlow 的 Key 形如 `pk-...`（DeepSeek 是 `sk-...`）；`base_url` 要换成 `https://api.siliconflow.cn/v1`。一次传 100 条若报批量上限 → 每 20 条一批。

### 31.3 余弦相似度手写

```python
from math import sqrt
def cosine(a, b):
    return sum(x*y for x, y in zip(a, b)) / (sqrt(sum(x*x for x in a)) * sqrt(sum(y*y for y in b)))
```

0.9 很像、0.1 几乎无关；**看排序不看绝对值**（没有「0.5 以下不相关」的阈值）。

### 31.4 chromadb 默认 embedding 下载太慢 → 自定义 EmbeddingFunction 复用 bge-m3

默认用 all-MiniLM-L6-v2 ONNX（~80MB）从 HF 下（实测 5 分钟才 4MB）。改用：

```python
import chromadb
from chromadb import EmbeddingFunction

class BgeEF(EmbeddingFunction):
    def __call__(self, input):
        return embed(input)      # 复用上面的 SiliconFlow embed()
    def name(self):
        return "bge-m3"

db = chromadb.PersistentClient(path="data/chroma")
col = db.get_or_create_collection(name="jobs_bge", embedding_function=BgeEF())
```

集合名要 3–512 字符（字母数字 . _ -）；`t` 这种短名会报 `InvalidArgumentError`。出现 `DeprecationWarning: __init__` 可忽略。

### 31.5 其他小坑

- `texts` 里混进 dict（`texts.append(dict(...))`）→ embed 报错；要 append 拼好的字符串。
- 忘了 `vecs = embed(texts)` → `NameError: name 'vecs' is not defined`。
- `sqrt` 未 import → `NameError: name 'sqrt' is not defined`。
- `res["distances"]` 在 cosine 空间 = `1 − 相似度`（0.30 ↔ 相似 0.70）。

### 31.6 chroma 的 distance 是 L2 平方距离，不是 1 − cos

chroma 1.x 默认空间是 l2；bge-m3 向量已归一化 → `d = 2 − 2·cos`，即 **`cos = 1 − d/2`**。
实测：问「北京招 Python」d = 0.825/0.841/0.884 → cos = 0.5875/0.5795/0.558，与 D48 手算一致。
判读：d < 0.8 ≈ 比较像（cos>0.6）；d ≈ 1（cos 0.5）勉强；d > 1 基本不相关。

### 31.7 用法注意

- `PersistentClient(path="data/chroma")` 落盘；`if col.count() == 0: col.add(...)` 幂等（重启后「已有数据，跳过」）。
- 字面命中 ≠ 匹配：`广州` 只出现在公司名「广州优岸美致时装有限公司」里；`运营` 9 条里 7 条是「AFC运营设备维修 / 轨道运营公司」——关键词覆盖要按字段值看，别按字符串看。

## 32. 切块、元数据与过滤（D50）

### 32.1 切块参数：先分组量长度，再定 size/overlap

按 `城市` 分组 51 篇（最长 870、最短 52、北京 518）；`size=500, overlap=50` → 257 块（min 52 / max 500 / avg 421）；`docs/journal.md` 91715 字 → 204 块（尾块 365）。
滑动窗口：`start += size - overlap`；`while start < len(text): chunks.append(text[start:start+size])`。

### 32.2 元数据与入库

```python
db = chromadb.PersistentClient(path="data/chroma")
col = db.get_or_create_collection(name="jobs_kb", embedding_function=BgeEF())
for name, text in docs:
    for i, ch in enumerate(split_text(text)):
        ids.append(f"{name}-{i}")
        chunk_texts.append(ch)
        metas.append({"source": "jobs_d31_clean.csv" if name != "journal" else "docs/journal.md",
                      "title": f"{name}岗位" if name != "journal" else "journal",
                      "city": name if name != "journal" else ""})
if col.count() == 0:
    col.add(ids=ids, documents=chunk_texts, metadatas=metas)
```

### 32.3 改切块参数要重建集合（增量入库 = 老块残留）

`col.count() != 0` 直接跳过 → 改了 size/overlap 或文档后仍是旧块。重建：
`db.delete_collection("jobs_kb")` 再 `get_or_create_collection(...)`；或换集合名（如 `jobs_kb_v2`）。

### 32.4 where 过滤（混合库必用）

```python
col.query(query_texts=["北京招 Python 的岗位有哪些"], n_results=5,
          where={"source": "jobs_d31_clean.csv"})   # 或 {"city": "北京"}
```

- 不过滤：top5 混进 3 块 journal（0.705/0.826/0.826）—— journal 里复盘也写了「北京」「Python」「embed」。
- 过滤 source 后：北京 0.777、东城 0.832、长安 0.859、桥西 0.866、四川 0.925。
- 过滤 city=北京：只剩北京 2 块——0.776（500 字块）与 0.941（68 字尾块）。

### 32.5 切块观察

- 北京篇 518 字 → 500 + 68（尾块偏短）；东城 870 → 500 + 420；想整篇不切可把 size 调到 900。
- 语义相似 ≠ 真相关：检索只是排序，是否答得上要交给 D51 的 Prompt 兜底（「无关就说没有」）。

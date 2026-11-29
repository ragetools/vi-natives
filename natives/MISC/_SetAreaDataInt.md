---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_AREA_DATA_INT

```c
// 0xB3A33482906E998C
BOOL _SET_AREA_DATA_INT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C1A5B0",
 "calls": 43,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "143c1cd10: same as 0xAF19 with value vtable 0x146323110 (isType 2, ctor 145925bf0), the type 0xE147 reads; scripts pass (area, 0xEE7940CC or 0xEDAF16BE, 1/2/3)"
}
```

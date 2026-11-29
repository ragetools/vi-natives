---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_AREA_DATA_BOOL

```c
// 0x91C24DBF39E12254
BOOL _SET_AREA_DATA_BOOL(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C1A4F0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(area, key, bool) -> bool: 143c1d770 uses 143c1d200, the area key/value extension 0x9b that _SET_AREA_DATA_INT (0xB3A3) and 0xAF19 (_SET_AREA_DATA_HASH estimate) write; same 3-cell -> 1 shape as SET_AREA_DATA_INT; BOOL < HASH < INT matches the handler order 91C2 < AF19 < B3A3"
}
```

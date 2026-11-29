---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_AREA_DATA_INT

```c
// 0xE147135ADF6A01CF
BOOL _GET_AREA_DATA_INT(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C19330",
 "calls": 21,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "142083000: same lookup as 0x81EB with isType(2), *out = value+8; type-2 values are written by 0xB3A3 (value vtable 0x146323110, isType 2), which scripts call with 1/2/3, so the type is an int"
}
```

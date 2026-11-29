---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _DELETE_GRAVITY_WELL

```c
// 0xB43F5E0F3C2A7E5C
void _DELETE_GRAVITY_WELL(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05470",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(type hash, id): FUN_1450f80c0 finds the type record (table 0x1492d8270), FUN_143c50540 removes id from set +0x120; scripts call it only when 0x3811(type,id) is true, on ids returned by CREATE_GRAVITY_WELL (0xCF8D) for 40 types; sorts after CREATE_GRAVITY_WELL and before 0x3811"
}
```

---
ns: PED
aliases: ["_GET_OVERRIDE_FLOAT_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_OVERHEAD_OFFSET_FOR_PED

```c
// 0x42FC214F767259A1
float _GET_OVERHEAD_OFFSET_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCB7F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "reads an anim/effect float param (FUN_1430c85e0), buckets it and returns a value from one of two tables chosen by ped info +0x2b bit 3; scripts use the result as a Z offset added to a position | third blind reading agrees: _GET_OVERHEAD_OFFSET_FOR_PED"
}
```

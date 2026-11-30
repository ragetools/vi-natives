---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _BLOCK_PED_GETUP_FOR_TIME

```c
// 0xC3085EDD7CED87A3
void _BLOCK_PED_GETUP_FOR_TIME(Ped p0, int ms);
```

## Parameters
* **p0**:
* **ms**:

## Research
```json
{
 "rva": "0x04BC6F20",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "creates ped component (+0x1F38) and sets dword +0x198 = max(itself, now + ms); scripts pass 2500..15000, e.g. 15000 right after _REQUEST_RAGDOLL_FOR_PED \"relax\" 15000 | blind second reading: _BLOCK_PED_GET_UP_FOR_TIME"
}
```

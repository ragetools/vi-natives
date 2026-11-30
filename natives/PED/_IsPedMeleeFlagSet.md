---
ns: PED
confidence: rage.tools exe-ghidra-adjudicated
---
## _IS_PED_MELEE_FLAG_SET

```c
// 0x103436A0113B31BA
BOOL _IS_PED_MELEE_FLAG_SET(Ped p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x04BD1120",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, n) tests bit n of the bitset +0x628 in the melee/brawling component; the clear twin 0xCF589DFC76C97EBE clears the same bitset, and introboatchase tests bit 18 then clears 18 with it. | adjudicated (A)"
}
```

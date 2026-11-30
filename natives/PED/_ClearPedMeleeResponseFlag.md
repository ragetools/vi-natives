---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_PED_MELEE_RESPONSE_FLAG

```c
// 0xCF589DFC76C97EBE
void _CLEAR_PED_MELEE_RESPONSE_FLAG(Ped p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Research
```json
{
 "rva": "0x04BC8110",
 "calls": 90,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, bit): clears a bit of the 64-bit set at +0x628 of the melee component (dirty bit 0x100), next to the melee (+0x610) and target (+0x620) action-disable sets; called in melee/target flag cleanups | blind second reading: _CLEAR_PED_MELEE_STYLE_FLAG"
}
```

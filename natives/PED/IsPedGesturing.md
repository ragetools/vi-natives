---
ns: PED
confidence: rage.tools exe-behaviour+list-medium
---
## IS_PED_GESTURING

```c
// 0x4983A0AA5394A213
BOOL IS_PED_GESTURING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD0660",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> FUN_144be7bc0 -> FUN_140b9a7d0: component 0x21 (FUN_144f20ff0) handle +0x58/+0x5c to an anim/speech-side object (lock table 0x14ab73240) whose 64-bit state mask +0x80 bit 0x1e is tested (FUN_14110ee30); every call site tests the player and makes a companion reply (IS_PED_FACING_PED, beside IS_PED_JUMPING), as a gesture reaction; only candidate, sorts IS_PED_FLEEING < x < IS_PED_GOING_INTO_C"
}
```

---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _LATCH_OBJECT_JOINT

```c
// 0x5C99C16D0BAD88EF
void _LATCH_OBJECT_JOINT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04503DA0",
 "calls": 221,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, joint index): FUN_144515360 checks the joint (FUN_14450d410), then tail-jumps to 0x140488dd0 = MOV R8B,1; JMP FUN_140488de0, while the shipped _UNLATCH_OBJECT_JOINT (0xF9576EEE, 0x450a310) reaches FUN_140488de0 through 0x140488dc0 = XOR R8D,R8D: the same core with the flag inverted, so this is its pair; sorts between _IS_SWITCH_PARTNER_ACTIVE (0x4503d50) and _MODIFY_INFINITE_TRAIL_VISION "
}
```

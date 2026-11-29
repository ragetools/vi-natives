---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_IS_SWITCH_PARTNER_ACTIVE

```c
// 0x9A6A856B3A41D3AB
void _SET_IS_SWITCH_PARTNER_ACTIVE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04506590",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool) -> FUN_1445128e0 writes player manager DAT_14a94b7a8 +0x13c, the byte _IS_SWITCH_PARTNER_ACTIVE (0x11826210DD9800F0) returns; story scripts clear it with 0xABFD1F427D5D3214(0); SET_ plus the getter name so it sorts before the joint/light run"
}
```

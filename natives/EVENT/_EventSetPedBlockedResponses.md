---
ns: EVENT
confidence: rage.tools exe-behaviour-medium
---
## _EVENT_SET_PED_BLOCKED_RESPONSES

```c
// 0x29EE980A60D27C04
void _EVENT_SET_PED_BLOCKED_RESPONSES(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C08700",
 "calls": 1171,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "same bracket; (ped, mask): for a ped (+0xb4 type 10) whose decision-maker store (DAT_1492c7410) holds entry 0xa7af5cdd, stores ~mask & (2^51-1) at +0xe0 of the slot-0x3f component and drops its pending list (FUN_1419c31e0); 841 of 1171 calls pass 0 (block nothing)"
}
```

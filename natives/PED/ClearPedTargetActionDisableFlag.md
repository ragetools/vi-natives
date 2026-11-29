---
ns: PED
confidence: rage.tools exe-behaviour+list
---
## CLEAR_PED_TARGET_ACTION_DISABLE_FLAG

```c
// 0xE938BD84E5FBA373
void CLEAR_PED_TARGET_ACTION_DISABLE_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC84B0",
 "calls": 164,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "RDR2 name; clears a bit of the second ped bitset +0x620 (FUN_141a0d330(ped,flag,0)) parallel to the +0x610 set; its setter 0x66E4AFB22913D6D9 sits between SET_PED_SWEAT and SET_PED_USING_ACTION_MODE (fits SET_PED_TARGET_ACTION_DISABLE_FLAG); the only free T name in CLEAR_PED_ENV_DIRT..WETNESS"
}
```

---
ns: PED
confidence: rage.tools exe-behaviour+list
---
## SET_PED_TARGET_ACTION_DISABLE_FLAG

```c
// 0x66E4AFB22913D6D9
void SET_PED_TARGET_ACTION_DISABLE_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA820",
 "calls": 334,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, flag): FUN_141a0d330(ped, flag, 1) sets bit flag in the 64-bit set +0x620 of component 0x2002a (dirty bit 0x12); its clear path FUN_141a0d330(ped, flag, 0) is the shipped CLEAR_PED_TARGET_ACTION_DISABLE_FLAG (0xE938BD84E5FBA373, same offset, same helper); RDR2 name, sorts in SET_PED_SWEAT..SET_PED_USING_ACTION_MODE, not taken, cells fit"
}
```

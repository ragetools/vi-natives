---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _SUPPRESS_PED_EVENT_GROUP

```c
// 0x485DD97F8E207DDE
void _SUPPRESS_PED_EVENT_GROUP(Ped p0, int groupMask);
```

## Parameters
* **p0**:
* **groupMask**:

## Research
```json
{
 "rva": "0x04BDC440",
 "calls": 227,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "FUN_142cfae10 walks the event type registry and sets bit[type] in the ped's suppressed-event mask +0x5ac (the one _SUPPRESS_PED_EVENT_TYPE writes) for every type whose category flags match the mask. Scripts pass 8, 512 among _SUPPRESS_PED_EVENT_TYPE calls.",
 "estimate": "PED::_SUPPRESS_PED_EVENT_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, mask): FUN_142cfae10 walks the global type registry DAT_14abb6910 (0x40-byte entries: type +0, category flags +8, priority byte +0x1c that FUN_142cfff40 sorts by) and sets bit[type] in the 128-bit mask +0x5ac of component FUN_144f013e0 for each type whose category matches; 7953 is the inverse; GROUP is a guess for the category mask"
}
```

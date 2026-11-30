---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_PED_MELEE_ACTION_DISABLE_FLAG

```c
// 0x5117488EEC420EA9
void _CLEAR_PED_MELEE_ACTION_DISABLE_FLAG(Ped p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Research
```json
{
 "rva": "0x04BC7F50",
 "calls": 363,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, flag): clears one bit of the 64-bit set at +0x610 of the melee/brawl component and updates dirty bit 0x8000; set twin is _SET_PED_MELEE_ACTION_DISABLE_FLAG; scripts pair it with CLEAR_PED_TARGET_ACTION_DISABLE_FLAG per flag",
 "estimate": "PED::_CLEAR_PED_MELEE_ACTION_DISABLE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_141b2d7b0(ped,flag,0) clears a bit of component 0x2002a +0x610; flags share the enum of the +0x620 set whose clear is CLEAR_PED_TARGET_ACTION_DISABLE_FLAG, so the suffix ACTION_DISABLE_FLAG is likely; tighter bracket from shipped neighbours: clear after _CLEAR_PED_MAX_MOVE_BLEND_RATIO (high), setter 0x9342 after SET_PED_MAX_TIME_UNDERWATER and before SET_PED_MIN_MOVE_BLEND_RATI"
}
```

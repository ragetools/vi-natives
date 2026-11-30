---
ns: PED
aliases: ["_ENABLE_TIMED_PED_OVERRIDE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _FADE_PED_DAMAGE_BY_ZONE

```c
// 0xEDFA1696DFAA29EF
void _FADE_PED_DAMAGE_BY_ZONE(Ped p0, int zone, float duration);
```

## Parameters
* **p0**:
* **zone**:
* **duration**:

## Research
```json
{
 "rva": "0x04BC9BA0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "ped damage-decal comp (shared with CLEAR_PED_DAMAGE_DECAL_BY_ZONE/CLEAR_PED_BLOOD_DAMAGE_BY_ZONE) -> FUN_1439e1760(slot, zone, 'All', float, 4); script calls (ped,1,10.0) else instant 0x778E(ped,1) | third blind reading agrees: _FADE_OUT_PED_BLOOD_DAMAGE_BY_ZONE"
}
```

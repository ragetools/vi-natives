---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MODE_TYPE

```c
// 0xD1E1C64DF6DEA04F
void _SET_PED_MODE_TYPE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDA0C0",
 "calls": 781,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MODE_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, mode<5, bool): FUN_144be0420 sets 0x8000000 at component FUN_144ef6280 +0x1c for modes 1-2, clears bit 3 of +0x1688, then FUN_140a00f00(mode, bool); getter C70D sits in GET_PED_MAX_STAMINA..GET_PED_MONEY and the setter in SET_PED_MIN_MOVE_BLEND_RATIO..SET_PED_MONEY, so the shared noun starts MIN_[N-Z], MI[O-Z] or MO[A-N]; meaning unknown"
}
```

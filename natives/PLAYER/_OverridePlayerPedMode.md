---
ns: PLAYER
confidence: rage.tools estimate low
---
## _OVERRIDE_PLAYER_PED_MODE

```c
// 0x1AA4540B8F029320
void _OVERRIDE_PLAYER_PED_MODE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8E790",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_OVERRIDE_PLAYER_PED_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 1426383b0(bool ^ 3, 0, 0): reapplies mode 2 or 3 (table 0x146204040) to the local player ped DAT_14ab56e38; no call site; sorts between NUM_CRIMES_SUPPRESSED and _PAUSE_SCRIPT_TIMER"
}
```

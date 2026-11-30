---
ns: PLAYER
aliases: ["_OVERRIDE_PLAYER_PED_MODE"]
confidence: rage.tools estimate low
---
## _OVERRIDE_PLAYER_PED_TEXTURE_QUALITY

```c
// 0x1AA4540B8F029320
void _OVERRIDE_PLAYER_PED_TEXTURE_QUALITY(BOOL p0);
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
 "estimate": "PLAYER::_OVERRIDE_PLAYER_PED_TEXTURE_QUALITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> mode = bool^3 (2 or 3) from table 0x146204040, reapplied to the local player ped DAT_14ab56e38 (texture-request checks per part). Script sets 1 when a timer state starts, 0 when it ends."
}
```

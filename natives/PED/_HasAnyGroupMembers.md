---
ns: PED
confidence: rage.tools estimate low
---
## _HAS_ANY_GROUP_MEMBERS

```c
// 0xB35BDC5ED8786CF9
BOOL _HAS_ANY_GROUP_MEMBERS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCEC50",
 "calls": 178,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_HAS_ANY_GROUP_MEMBERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped component FUN_145226dc0 +0x680 group id; FUN_1439a6a70 returns member count-1 != 0; after _GET_STAMINA_RECHARGE_MULTIPLIER and before _HAS_PED_EMOTIONAL_PRESET_LOADED/HAS_MOTION_TYPE_ASSET_LOADED (which disagree with each other); name a guess"
}
```

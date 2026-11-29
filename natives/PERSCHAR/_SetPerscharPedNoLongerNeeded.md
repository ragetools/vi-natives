---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_PED_NO_LONGER_NEEDED

```c
// 0x4B39FA852F2923A8
void _SET_PERSCHAR_PED_NO_LONGER_NEEDED(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDAE90",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_PED_NO_LONGER_NEEDED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash): FUN_144bdfaa0 -> record (FUN_144fcd1c0) sub-object FUN_141ad7a40 -> FUN_14284e970(obj,1) sets obj+0x12 = 1 (the flag 0xA21A sets from a handle); scripts call it right before SET_PED_AS_NO_LONGER_NEEDED or DELETE_PED on that perschar's ped; bracket _SET_PERSCHAR_OUTFIT < x < 0xA21A (_SET_PERSCHAR_PERSIST low) < _SET_PERSCHAR_POSITION"
}
```

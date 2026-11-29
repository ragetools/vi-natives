---
ns: PED
confidence: rage.tools estimate low
---
## _FIND_CLOSEST_ENTITY_FOR_PED

```c
// 0x13B739484ECAD9A9
Entity _FIND_CLOSEST_ENTITY_FOR_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF3930",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "PED::_FIND_CLOSEST_ENTITY_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool vehiclesOnly) -> entity: in one mode reads the ped's list at component+0x10A0 (0xC0 entries, +0xB4==1), otherwise scans up to 5 nearby entities (thunk_FUN_145430280) accepting the first that FUN_14096adb0 rates 1, type 2 only when the bool is set; relation unread; FIND_ family fits ENABLE_STALL_WARNING_SOUNDS < x < FREEZE_RADIO_STATION"
}
```

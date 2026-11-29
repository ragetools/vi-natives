---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_PLAYER_IN_SCRIPT_AREA_EVENT_TRIGGER

```c
// 0x02A538AE86A73FC5
BOOL _IS_PLAYER_IN_SCRIPT_AREA_EVENT_TRIGGER(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C19F80",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_IS_PLAYER_IN_SCRIPT_AREA_EVENT_TRIGGER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (area, hash) -> bool: 143c1e330 scans the player ped (DAT_14ab56e38) component 144da6540 list +0x1394/+0x1398 of 12-byte {area, hash, ?} entries; scripts first add the trigger with 0x8077 (add area event trigger) on the same (area, hash) then test this; bracket _IS_GAMEMODE_CONTENT_ACTIVE..IS_POINT_IN_SCRIPT_AREA"
}
```

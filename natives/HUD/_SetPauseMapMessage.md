---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_PAUSE_MAP_MESSAGE

```c
// 0x839E2CE34F6E837D
void _SET_PAUSE_MAP_MESSAGE(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE240",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_PAUSE_MAP_MESSAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (localized text object): script-heap object -> FUN_1444cef80 copies its string (max 0x200) into the UI source DAT_149e24de8 +0x330 and notifies (FUN_142396e20); scripts pass _CREATE_LOCALIZED_TEXT(...) right after _SET_PAUSEMAP_COORDS_WITH_RADIUS(_GET_WAYPOINT_COORDS...); which screen shows it is a guess"
}
```

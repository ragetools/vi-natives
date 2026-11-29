---
ns: MISC
confidence: rage.tools estimate medium
---
## _DELETE_SCRIPT_AREA

```c
// 0x375442F85CEAD890
int _DELETE_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C1A390",
 "calls": 1160,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_DELETE_SCRIPT_AREA",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among HAS_MAP_STATE_PENDING_CHANGE < IS_ENTITY_IN_ELEVATOR < IS_GAMEMODE_CONTENT_ACTIVE < IS_POINT_IN_SCRIPT_AREA < DELETE_SCRIPT_AREA < REMOVE_MAP_STATE_REQUEST < SET_SCRIPT_AREA_COORDS < SUMMON_ELEVATOR_TO_FLOOR < SET_VEHICLE_IS_WANTED; no bracket; 0x141397590: obj=0x1413975d0(id), 0x145428ae0 detaches every component (types <0xd1) and removes the id from table 0x"
}
```

---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_SEGMENT_SPEED_LIMIT_FOR_VEHICLE

```c
// 0x0E2EAF351DD42328
float _GET_SEGMENT_SPEED_LIMIT_FOR_VEHICLE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A85BD0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(vehicle, bool mph) -> float: driver component 144e24640 road link +0x650/+0x658 or path node +0x798 (region table DAT_14a9e88c0, 0x34-byte links) half-float +0x24, -1.0 (0x145fc6f48) when none, times 2.2369 (m/s to mph, 14127b340) when the bool is set; scripts compare GET_ENTITY_SPEED with max(15 or 45, it); the word SEGMENT is chosen to sort before GET_SELECTED_PED_WEAPON"
}
```

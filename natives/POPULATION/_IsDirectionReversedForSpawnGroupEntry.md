---
ns: POPULATION
aliases: ["_IS_DIRECTION_REVERSED_FOR_LINK"]
confidence: rage.tools estimate low
---
## _IS_DIRECTION_REVERSED_FOR_SPAWN_GROUP_ENTRY

```c
// 0x98DD4F2C716723DD
BOOL _IS_DIRECTION_REVERSED_FOR_SPAWN_GROUP_ENTRY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502B70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "POPULATION::_IS_DIRECTION_REVERSED_FOR_SPAWN_GROUP_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "bounds-checks group < DAT_14a951d10 and entry < the group's u16 count, returns byte +0x19 of DAT_14a951d08[group][entry]; script calls it beside _GET_COORDS_OF_AMBIENT_SPAWN_GROUP_ENTRY and a heading from atan2, passing the bool on"
}
```

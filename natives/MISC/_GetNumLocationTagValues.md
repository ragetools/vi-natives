---
ns: MISC
aliases: ["GET_NTH_PLAYER_SPAWN_COORDS"]
confidence: rage.tools estimate low
---
## _GET_NUM_LOCATION_TAG_VALUES

```c
// 0x11B15EEA1371A386
Entity _GET_NUM_LOCATION_TAG_VALUES(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500800",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_NUM_LOCATION_TAG_VALUES",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517540: binary search of a registry (FUN_142b321a0) by key, returns an array view {+8 pointer, +4 count, 4}; shared.cs reads its count and element 0"
}
```

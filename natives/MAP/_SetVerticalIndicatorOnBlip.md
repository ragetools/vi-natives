---
ns: MAP
aliases: ["_SET_TRACKED_POINT_ACTIVE"]
confidence: rage.tools estimate low
---
## _SET_VERTICAL_INDICATOR_ON_BLIP

```c
// 0xB4FE99E6417FB9C0
BOOL _SET_VERTICAL_INDICATOR_ON_BLIP(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C3F90",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MAP::_SET_VERTICAL_INDICATOR_ON_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444ed610: same as 0x08D5 but writes the blip modifier byte +0x31 (and +0x37 dirty); returns found; called with 1 after 0x62918CED on a fresh blip; meaning a guess"
}
```

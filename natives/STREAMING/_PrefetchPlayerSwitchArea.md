---
ns: STREAMING
aliases: ["_PREFETCH_SWITCH_DESTINATION"]
confidence: rage.tools estimate low
---
## _PREFETCH_PLAYER_SWITCH_AREA

```c
// 0xF9E86A6458EF1A4B
void _PREFETCH_PLAYER_SWITCH_AREA(Vector3 p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04460B70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STREAMING::_PREFETCH_PLAYER_SWITCH_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "Only while no player switch runs (1451ed070 false, flag 1476d4d68 clear) calls the switch manager's 14265d0f0 with the position; story000 calls it once on a timer"
}
```

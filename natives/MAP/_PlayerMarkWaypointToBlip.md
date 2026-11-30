---
ns: MAP
aliases: ["_PLAYER_ADD_ROUTE_TO_BLIP"]
confidence: rage.tools estimate low
---
## _PLAYER_MARK_WAYPOINT_TO_BLIP

```c
// 0x0CC0B6F6B3F609C7
void _PLAYER_MARK_WAYPOINT_TO_BLIP(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045043D0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MAP::_PLAYER_MARK_WAYPOINT_TO_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "Builds a target from a blip on the local player's waypoint component (shared with SET_WAYPOINT_OFF), then mode 0 adds it via FUN_1428251f0, mode 1 via FUN_142828bf0 with 0x188B8279; scripts fall back to 0x6D02 with coords."
}
```

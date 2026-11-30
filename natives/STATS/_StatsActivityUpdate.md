---
ns: STATS
aliases: ["_STATS_TRACKING_UPDATE"]
confidence: rage.tools estimate low
---
## _STATS_ACTIVITY_UPDATE

```c
// 0x02F2A0E141F18198
void _STATS_ACTIVITY_UPDATE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464B40",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STATS_ACTIVITY_UPDATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(int, int, int) -> 143334680 posts stats message 0xbd (sibling of 0xbe start, 0xbf result); gamemodes shooting range calls (id, 0, 0) then (id, f_24, 0)"
}
```

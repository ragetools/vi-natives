---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_TRACKING_UPDATE

```c
// 0x02F2A0E141F18198
void _STATS_TRACKING_UPDATE(int p0, int p1, int p2);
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
 "estimate": "STATS::_STATS_TRACKING_UPDATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, int) -> 143334680 posts message 0xbd; gamemodes shootingrange 0xFF992F08 calls (id, 0, 0) then (id, f_24, 0)"
}
```

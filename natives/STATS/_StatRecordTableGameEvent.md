---
ns: STATS
aliases: ["_STAT_TABLE_GAME_EVENT"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_TABLE_GAME_EVENT

```c
// 0xC42F5B30F87E8D0F
void _STAT_RECORD_TABLE_GAME_EVENT(int p0, BOOL p1, BOOL p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04464590",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_TABLE_GAME_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts stats event 0xbb via 143334410 (shared with 0x23F90D5D); 0x9EDAAB12 passes a HashString of the table game (pool) and flags for outcome."
}
```

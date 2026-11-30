---
ns: STATS
aliases: ["_STAT_UPDATE_RECORD"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_TABLE_GAME_UPDATE

```c
// 0xDF17B6D96DBA3049
void _STAT_RECORD_TABLE_GAME_UPDATE(int p0, int p1, int p2, int p3, float p4);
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
 "rva": "0x044646E0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_TABLE_GAME_UPDATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts a stats event via 1433308c0 (ctor 14332c8e0 with a float); 0x9EDAAB12 Method_39 overrides pass (p3, p1, p2, 0, 0) and (p3, p1, 0, p2, f_2F8). Shape only."
}
```

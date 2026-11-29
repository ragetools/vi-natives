---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_UPDATE_RECORD

```c
// 0xDF17B6D96DBA3049
void _STAT_UPDATE_RECORD(int p0, int p1, int p2, int p3, float p4);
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
 "estimate": "STATS::_STAT_UPDATE_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, bool, int, int, float) -> 1433308c0 posts a stats message (ctor 14332c8e0 with a float); 0x7CCF4161 wrappers pass (p3, p1, p2, 0, 0) and (p3, p1, 0, p2, f_2F8); guess"
}
```

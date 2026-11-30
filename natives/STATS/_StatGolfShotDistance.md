---
ns: STATS
aliases: ["_STAT_GOLF_ROUND_TIME"]
confidence: rage.tools estimate low
---
## _STAT_GOLF_SHOT_DISTANCE

```c
// 0x2A136AFB59D3DF0C
void _STAT_GOLF_SHOT_DISTANCE(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04463950",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_STAT_GOLF_SHOT_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts message 0xb7 (int + float) via 1433339b0; golf program passes the course hash and the float p0.f_58 (best kept in f_54) when a course finishes"
}
```

---
ns: STATS
aliases: ["_STAT_OBJECTIVE_FINAL_STEP"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_OBJECTIVE_STEP

```c
// 0xB3482A05B38622A2
void _STAT_RECORD_OBJECTIVE_STEP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044643D0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_OBJECTIVE_STEP",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts a one-int stats event via 143330470; same objective hashes as 0xD247C081 (ao_show_l_exp) called when the step count reaches the last step; gamemodes passes the story objective id."
}
```

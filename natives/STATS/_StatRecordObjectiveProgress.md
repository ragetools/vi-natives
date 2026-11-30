---
ns: STATS
aliases: ["_STAT_OBJECTIVE_COMPLETE"]
confidence: rage.tools estimate low
---
## _STAT_RECORD_OBJECTIVE_PROGRESS

```c
// 0xD247C0815238CA93
void _STAT_RECORD_OBJECTIVE_PROGRESS(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464380",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_RECORD_OBJECTIVE_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts a stats event via 143330630 (140ca3670); syntheticslab (ao_deal_t_synth,1,0), showroomcontact (ao_show_l_exp,1,0), gamemodes (objective id, a, b) when a step completes."
}
```

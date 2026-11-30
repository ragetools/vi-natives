---
ns: STATS
aliases: ["_FILL_SCENARIO_POINT_DATA"]
confidence: rage.tools estimate low
---
## _FACTION_COMPOUND_METRIC_EVENT

```c
// 0x56AB15273612967B
void _FACTION_COMPOUND_METRIC_EVENT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x0445D5F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_FACTION_COMPOUND_METRIC_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "(faction hash, compound hash, int): builds a command from pool 148568a78 (14332e600) and queues it on the metric queue 14a922f98 (limit 0x100, flush flag +0x2031); shared.cs compound handler passes faction (criminal fallback), compound, state"
}
```

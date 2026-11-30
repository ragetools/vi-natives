---
ns: STATS
aliases: ["_GANG_COMPOUND_METRIC_A"]
confidence: rage.tools estimate low
---
## _FACTION_COMPOUND_METRIC_A

```c
// 0xEA14A239DDF47B1B
void _FACTION_COMPOUND_METRIC_A(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445D960",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_FACTION_COMPOUND_METRIC_A",
 "estimate_confidence": "low",
 "estimate_evidence": "(faction hash, compound hash): queues a pooled command (ctor 14332e850) from 148568a78 on the metric queue 14a922f98, same machinery as 56AB/EC87/95A9/84A0; shared.cs compound event handler; event unknown"
}
```

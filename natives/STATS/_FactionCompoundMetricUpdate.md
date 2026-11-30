---
ns: STATS
aliases: ["_FILTER_SCENARIO_TYPES"]
confidence: rage.tools estimate low
---
## _FACTION_COMPOUND_METRIC_UPDATE

```c
// 0xEC879BE0CF4540DF
void _FACTION_COMPOUND_METRIC_UPDATE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x0445D640",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_FACTION_COMPOUND_METRIC_UPDATE",
 "estimate_confidence": "low",
 "estimate_evidence": "sibling of 56AB: same pooled metric command (ctor 14332e5d0) queued on 14a922f98 with (faction hash, compound hash, int); one call at the end of a shared.cs compound event method; word guessed"
}
```

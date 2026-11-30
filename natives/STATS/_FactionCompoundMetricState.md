---
ns: STATS
aliases: ["_GANG_COMPOUND_METRIC_STATE"]
confidence: rage.tools estimate low
---
## _FACTION_COMPOUND_METRIC_STATE

```c
// 0x84A07D673D6789C5
void _FACTION_COMPOUND_METRIC_STATE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x0445DA00",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_FACTION_COMPOUND_METRIC_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(faction, compound, int): pooled metric command (ctor 14332e880 keeps the int at +0x20) queued on 14a922f98; shared.cs passes the compound's new state p2 right after 56AB"
}
```

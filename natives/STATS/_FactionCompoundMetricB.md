---
ns: STATS
aliases: ["_GANG_COMPOUND_METRIC_B"]
confidence: rage.tools estimate low
---
## _FACTION_COMPOUND_METRIC_B

```c
// 0x95A9533DC8877A64
void _FACTION_COMPOUND_METRIC_B(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445D9B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STATS::_FACTION_COMPOUND_METRIC_B",
 "estimate_confidence": "low",
 "estimate_evidence": "(faction hash, compound hash): same pooled metric command family (ctor 14332e820) queued on 14a922f98; shared.cs sends it first on compound event 4; event unknown"
}
```

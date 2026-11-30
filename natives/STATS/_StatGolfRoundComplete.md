---
ns: STATS
aliases: ["_STAT_GOLF_HOLE_IN_ONE"]
confidence: rage.tools estimate low
---
## _STAT_GOLF_ROUND_COMPLETE

```c
// 0x488C21F73A69C576
void _STAT_GOLF_ROUND_COMPLETE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04463850",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STAT_GOLF_ROUND_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "Posts message 0xb9 (143333da0); golf program maps its course to dinogolf/0x26456FD0/0xFA872B31 and calls it when two stroke counters are equal"
}
```

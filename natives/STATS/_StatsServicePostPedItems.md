---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_SERVICE_POST_PED_ITEMS

```c
// 0xC4388B49EE7538BA
void _STATS_SERVICE_POST_PED_ITEMS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464CC0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STATS_SERVICE_POST_PED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> 14447beb0: 140d0c870 gets a component of the ped in DAT_14ab56e38 (+0x9c id, 1450ab0d0), then 143327f80(id, comp) walks its entries matching the id and posts messages to the same 0x148568a78 queue; placeholder word"
}
```

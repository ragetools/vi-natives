---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_ITEM_CONSUMED_BY_PED

```c
// 0x75799611F6C92911
void _STAT_ITEM_CONSUMED_BY_PED(Entity p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04464110",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "STATS::_STAT_ITEM_CONSUMED_BY_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, item hash, bool) -> 14447c4e0 (14133bbd0, 143332580); callers pass a character ped from 0x50B831D1(hash) with \"food\" 0xA34B1939 / \"drink\" 0x543652CE"
}
```

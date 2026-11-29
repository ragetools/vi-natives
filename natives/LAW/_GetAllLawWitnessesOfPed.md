---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_ALL_LAW_WITNESSES_OF_PED

```c
// 0x920EFDFEADD08B9C
void _GET_ALL_LAW_WITNESSES_OF_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E84950",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_GET_ALL_LAW_WITNESSES_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, itemset): 143eb36c0 collects up to min(10, 256-size) entities under global lock 14751ad38 and appends them to the itemset; script then calls 3084(item, player)"
}
```

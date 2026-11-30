---
ns: ITEMSETS
aliases: ["_GET_KNOWN_PEDS_IN_RADIUS"]
confidence: rage.tools estimate low
---
## _GET_LAW_TARGETS_IN_SPHERE

```c
// 0x8B9AAE89F3C6D24C
void _GET_LAW_TARGETS_IN_SPHERE(Vector3 p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E86580",
 "calls": 102,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ITEMSETS::_GET_LAW_TARGETS_IN_SPHERE",
 "estimate_confidence": "low",
 "estimate_evidence": "Spatial query 1453e2820 on tree 14ab72e08 (type masks 0xc0/0x80, shared with GET_RANDOM_VEHICLE_IN_SPHERE) around coords/radius, up to 32 entities added to the itemset; scripts use it with wanted level > 0 and 40.0. Law noun guessed."
}
```

---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GANG_COMPOUND_METRIC_STATE

```c
// 0x84A07D673D6789C5
void _GANG_COMPOUND_METRIC_STATE(int p0, int p1, int p2);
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
 "estimate": "UNKNOWN::_GANG_COMPOUND_METRIC_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (faction hash, compound hash, int): same queued stub command (ctor 14332e880 stores the third int at +0x20); shared.cs func_54680C passes the compound's new state p2 after 56AB; words guessed"
}
```

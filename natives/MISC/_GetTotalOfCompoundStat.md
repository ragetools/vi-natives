---
ns: MISC
aliases: ["_GET_TOTAL_OF_TERRITORY_STAT"]
confidence: rage.tools estimate low
---
## _GET_TOTAL_OF_COMPOUND_STAT

```c
// 0xE7175C2A1C48FDFE
int _GET_TOTAL_OF_COMPOUND_STAT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0CA20",
 "calls": 33,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_TOTAL_OF_COMPOUND_STAT",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound hash, kind) -> compound record (142ace480) int +8/+0xc/+0x10/+0x14 for kinds 6/8/9/10, else 0. Scripts test kind 8 > 0 on compoundkingfishers* and kind 9 > 0 over a compound list."
}
```

---
ns: LAW
confidence: rage.tools estimate low
---
## _ABSOLVE_PED_WITNESS_RECORDS

```c
// 0x765EEACC6CBCDD50
void _ABSOLVE_PED_WITNESS_RECORDS(Entity p0, int p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C041B0",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "LAW::_ABSOLVE_PED_WITNESS_RECORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "Sorts after _ABSOLVE_PED_FROM_WITNESSES. Under the law lock walks the ped's record map for the jurisdiction hash and clears records matching the other ped (null = all). Scripts call it with \"law\" right after 0x0E31 clears crimes."
}
```

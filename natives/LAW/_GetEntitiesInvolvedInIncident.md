---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_ENTITIES_INVOLVED_IN_INCIDENT

```c
// 0x6EB039853E3CE8B9
void _GET_ENTITIES_INVOLVED_IN_INCIDENT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E853D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_GET_ENTITIES_INVOLVED_IN_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds a record in pool 0x14a02ceb8 whose id (+0x2c2c) equals arg 0 (same pool as law incidents), collects its entities (145501e50) and adds them to the itemset; script iterates the itemset after the call."
}
```

---
ns: MISC
aliases: ["_GET_ELEMENT_INDEX_FROM_GUID"]
confidence: rage.tools estimate low
---
## _GET_ELEMENT_COUNT_FROM_GUID

```c
// 0x88F0FDBEF5048BA8
Any _GET_ELEMENT_COUNT_FROM_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82EE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ELEMENT_COUNT_FROM_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Lock-free: keys the guid and looks it up in hash map 14a922cf8/d00, returning entry +0x18 as a short, 0 when absent. gamemodes passes it plus or minus a delta to 0x2476D325, its setter."
}
```

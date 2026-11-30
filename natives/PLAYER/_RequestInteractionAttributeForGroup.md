---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REQUEST_INTERACTION_ATTRIBUTE_FOR_GROUP

```c
// 0x19029EC4DFC9512D
void _REQUEST_INTERACTION_ATTRIBUTE_FOR_GROUP(int p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04505720",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_REQUEST_INTERACTION_ATTRIBUTE_FOR_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1445131b0 resolves the interaction group, validates the hash (FUN_1401b1e00) and queues {group, hash, 1} on the interaction library queue +0x7740; scripts call it next to _REQUEST_INTERACTION_PRIORITY."
}
```

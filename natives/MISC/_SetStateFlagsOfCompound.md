---
ns: MISC
aliases: ["_SET_STATUS_FLAGS_OF_COMPOUND"]
confidence: rage.tools estimate low
---
## _SET_STATE_FLAGS_OF_COMPOUND

```c
// 0xA88D9297C4D9358E
void _SET_STATE_FLAGS_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C163E0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_STATE_FLAGS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "ORs the mask into compound record +0x30 and, when it changed, posts an event to the compound manager; a clear twin 0xED8DCFCD exists"
}
```

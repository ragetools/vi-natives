---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _WORLD_STATE_SCRIPT_CAN_REQUEST

```c
// 0x79E95F6C9DC103FC
BOOL _WORLD_STATE_SCRIPT_CAN_REQUEST(Hash p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CDA070",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_WORLD_STATE_SCRIPT_CAN_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "same world state lookup, then 0x1438043f0(state, &script, 5, 0), the priority check 0xAAFE runs before it writes; scripts pair it with _WORLD_STATE_IS_REQUESTED_BY_SCRIPT before releasing"
}
```

---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DOOR_INTERACTION_MODE

```c
// 0x1DE879FD25AF2169
void _SET_DOOR_INTERACTION_MODE(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6E00",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_INTERACTION_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id, int) -> void: door entity component (142c13060 -> 14106b3a0) +0x10 = value; scripts set a stored value then 0; meaning of the field not identified; sorts between _SET_DOOR_FLAGS and _SET_DOOR_OPEN_RATIO"
}
```

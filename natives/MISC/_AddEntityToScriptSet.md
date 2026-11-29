---
ns: MISC
confidence: rage.tools estimate low
---
## _ADD_ENTITY_TO_SCRIPT_SET

```c
// 0x9280FD4026166EFA
BOOL _ADD_ENTITY_TO_SCRIPT_SET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FBD50",
 "calls": 228,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_ADD_ENTITY_TO_SCRIPT_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, id) -> bool: binary search of DAT_149e44d98 (0x130-byte entries) for the id, adds the entity (FUN_141d05e80); id from an object made by 0x0E602F844822A017; sorts first in the ADD_ run before the interaction adders; subsystem unidentified"
}
```

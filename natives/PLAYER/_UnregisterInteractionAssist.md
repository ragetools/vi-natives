---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_INTERACTION_ASSIST

```c
// 0x4A921D6297615511
void _UNREGISTER_INTERACTION_ASSIST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A410",
 "calls": 49,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_INTERACTION_ASSIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id) -> thunk_FUN_14199eac0 (disassembly): finds the id in the sorted 0x130-byte table 0x149e44d98 (lock 0x1478afb28) and zeroes +0x68; scripts call it on ids from 0x0E602F844822A017 (struct {vehicle, entity, -1.0, 2, 1, -1.0, 1}) and then zero the variable; sorts after _UNREGISTER_INTERACTIVE_FOCUS and before _UNREGISTER_INTERACTION_GROUP, which break order with each other (INTERA"
}
```

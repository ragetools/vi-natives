---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _IS_PERSISTENT_CHARACTER_SPAWNED

```c
// 0x39740738427EBD93
BOOL _IS_PERSISTENT_CHARACTER_SPAWNED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1F30",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_IS_PERSISTENT_CHARACTER_SPAWNED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle -> info (+0x50) +0x158 object byte +0x12; called with HAS_ENTITY_CLEAR_LOS_TO_ENTITY and IS_ENTITY_ON_SCREEN; sorts before _IS_PERSISTENT_CHARACTER_VALID"
}
```

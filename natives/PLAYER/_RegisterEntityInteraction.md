---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_ENTITY_INTERACTION

```c
// 0x43248C3614268FBD
int _REGISTER_ENTITY_INTERACTION(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x045049F0",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(entity descriptor*, params*) -> interaction handle: FUN_145bee080 builds descriptors (FUN_145071840/FUN_145bee410) and instantiates an interaction; scripts store the result and later test it with BF30 (interaction valid), set/clear bit 5 with 0x5960/0x9D69 and delete it with _UNREGISTER_STANDALONE_INTERACTION (0x00F6); INTERACTION < INTERACTIVE keeps it before _REGISTER_ENTITY_INTERACTIVE_FOCUS"
}
```

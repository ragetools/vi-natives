---
ns: ENTITY
aliases: ["_REGISTER_MAP_ENTITY_CALLBACK"]
confidence: rage.tools exe-ghidra-consensus
---
## _REGISTER_INTERACTION_CALLBACK

```c
// 0xF6EC0E721D91F1EA
BOOL _REGISTER_INTERACTION_CALLBACK(Entity p0, Any callback);
```

## Parameters
* **p0**:
* **callback**:

## Return value

## Research
```json
{
 "rva": "0x03C10580",
 "calls": 118,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves dynamic entity, gets/creates its component 0x16 and stores the delegate (+0x94) with the calling thread; returns TRUE on success. Scripts pass peds, props and pinned map entities with a member function; event meaning unknown. | blind second reading: _REGISTER_INTERACTION_CALLBACK"
}
```

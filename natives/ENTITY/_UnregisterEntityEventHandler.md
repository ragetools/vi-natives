---
ns: ENTITY
confidence: rage.tools exe-behaviour
---
## _UNREGISTER_ENTITY_EVENT_HANDLER

```c
// 0x82DF070BC4BF6B97
void _UNREGISTER_ENTITY_EVENT_HANDLER(Entity p0, int p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C17BE0",
 "calls": 1088,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "other half shipped: 0x51ABEE187023A594 = ENTITY::_REGISTER_ENTITY_EVENT_HANDLER stores (hash, delegate, script thread) in list 0 (+0x110) via 1437d3ef0; this handler removes the current script's list-0 entries for (entity, hash) via 1437d4820(comp, hash, thread, 0, filter); both share the event hashes (0xF925BA12 x65/x37, 0xE3A67C9D \"ScriptEvent\"); bracket UNPIN_MAP_ENTITY..UPDATE_PARTICLE_FX_LOOP"
}
```

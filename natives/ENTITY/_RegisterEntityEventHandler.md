---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_ENTITY_EVENT_HANDLER

```c
// 0x51ABEE187023A594
Entity _REGISTER_ENTITY_EVENT_HANDLER(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C10310",
 "calls": 3300,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "(Entity, event hash, System.Delegate) -> 2-cell handle: entity component FUN_144e688c0, FUN_1437d3ef0 hashes the event and stores the script delegate with the thread id (mode 0 table); call sites pass new System.Delegate(p0,&func) with hashes 0x2D024E98/0xD3DA7152; 3300 calls"
}
```

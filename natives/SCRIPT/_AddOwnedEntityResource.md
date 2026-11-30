---
ns: SCRIPT
aliases: ["_ADD_OWNED_ENTITY"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _ADD_OWNED_ENTITY_RESOURCE

```c
// 0xF9190E61D22BD052
Any _ADD_OWNED_ENTITY_RESOURCE(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C04AD0",
 "calls": 69,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "Builds script command type 0x36 (entity, two bools) and submits it to the current script handler (+0x378) like CREATE_SCENARIO_POINT_HASH, returning the 2-cell handle. Scripts register placed props (entity,1,1). | adjudicated (A)"
}
```

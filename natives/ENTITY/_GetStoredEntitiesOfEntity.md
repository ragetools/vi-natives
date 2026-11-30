---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_STORED_ENTITIES_OF_ENTITY

```c
// 0x4CE7928F8528FBC5
Any _GET_STORED_ENTITIES_OF_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13CC0",
 "calls": 84,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_STORED_ENTITIES_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Dynamic entity -> component (140d23460) list at +0xc0; builds a new script array of the entity handle at each item +0xf8; scripts gate it with 0x99AA (has the component) and 0xFEF0 (occupied) and iterate the entities."
}
```

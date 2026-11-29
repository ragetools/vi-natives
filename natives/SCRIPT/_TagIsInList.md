---
ns: SCRIPT
confidence: rage.tools estimate medium
---
## _TAG_IS_IN_LIST

```c
// 0x262848AD7AC0EF83
BOOL _TAG_IS_IN_LIST(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04467E60",
 "calls": 85,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_IS_IN_LIST",
 "estimate_confidence": "medium",
 "estimate_evidence": "order: (entity, list) -> 144471570: entity (CDynamicEntity, 1407ba630) -> its tag (141db6730, core of _TAG_GET_NAME_OF_ENTITY) -> 141e02a90 list of that tag (0x0556 core) == arg2; scripts test (entity, list hash); sorts after IS_IN_GROUP and before shipped _TAG_IS_REGISTERED"
}
```

---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_WEAPON_OBJECT_COMPONENTS

```c
// 0x6F96CA1470CDD36D
BOOL _REMOVE_WEAPON_OBJECT_COMPONENTS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8D4A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(object, hash array) -> bool: the same path as 0x097C with one 142551150 entry per array element; shared.cs passes the current parts (0xA090) that the new parts replace, then adds the new ones with 0x7EB4"
}
```

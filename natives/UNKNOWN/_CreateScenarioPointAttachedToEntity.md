---
ns: UNKNOWN
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_SCENARIO_POINT_ATTACHED_TO_ENTITY

```c
// 0x50B18F26E9C848CF
BOOL _CREATE_SCENARIO_POINT_ATTACHED_TO_ENTITY(Entity p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x0445D030",
 "calls": 39,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(entity, scenario type hash, bool, bool) -> bool: 1444876b0 resolves the type (14439df40), builds flags 0x4000 | bools<<27/<<25 and adds a point on the entity to the scenario point registry 14ab5d000 (14111b630), true on success; just before CREATE_SCENARIO_POINT_HASH_ATTACHED_TO_ENTITY"
}
```

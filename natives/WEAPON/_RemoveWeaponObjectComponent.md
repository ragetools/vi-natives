---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_WEAPON_OBJECT_COMPONENT

```c
// 0x097C22FBD51D88D4
BOOL _REMOVE_WEAPON_OBJECT_COMPONENT(Object p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8D440",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(object, hash) -> bool: CObject, component 144f39fd0, request built by 142551150(hash) and applied by 143b16cb0; shared.cs calls it only when 0x0BBE says the object has that part; one-hash form of 0x6F96; REMOVE_WEAPON_COMPONENT_FROM_WEAPON_OBJECT would sort before _REMOVE_WEAPON_FROM_PED_BY_GUID"
}
```

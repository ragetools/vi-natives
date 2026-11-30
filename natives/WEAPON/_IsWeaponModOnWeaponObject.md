---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _IS_WEAPON_MOD_ON_WEAPON_OBJECT

```c
// 0x0BBE7D0D80981DB3
BOOL _IS_WEAPON_MOD_ON_WEAPON_OBJECT(Object p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8B2B0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(object, hash) -> CObject (14133bbd0), weapon-object component 144eaa5a0 +0x28 list (14120e7f0: count +0x1c, entries whose +0x20 == hash); scripts add only the parts it lacks (0x7EB4) and call 0x097C(obj, hash) only when it holds; GTA V HAS_WEAPON_GOT_WEAPON_COMPONENT does not sort here"
}
```

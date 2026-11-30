---
ns: WEAPON
aliases: ["GET_WEAPON_OBJECT_TINT_INDEX"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_WEAPON_TYPE_FROM_OBJECT

```c
// 0xCBF8B37FBB89EB79
int _GET_WEAPON_TYPE_FROM_OBJECT(Object p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87C00",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(object) -> hash: CObject (0x9CEC50B6), component 144eaa5c0 +0x1f08 weapon info -> +0x10 hash; scripts pass it to _IS_WEAPON_THROWABLE and store it for weapon objects; WEAPON_OBJECT_FROM_PED < WEAPON_TYPE < WEAPONTYPE_GROUP",
 "scripthook_vi_guess": "GET_WEAPON_OBJECT_TINT_INDEX",
 "scripthook_vi_confidence": "inferred-medium"
}
```

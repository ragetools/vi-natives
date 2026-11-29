---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_HAS_PED_GOT_WEAPON

```c
// 0xD682BA28A7788719
BOOL _GET_HAS_PED_GOT_WEAPON(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A83300",
 "calls": 45,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, weaponHash) -> bool: ped inventory 1450ab0d0 +0x190, weapon definition by hash 140081790, 141614b50 with an empty guid; HAS_PED_GOT_WEAPON is a different handler (0x770BD74372134FD0) and the bracket (after GET_ENTITY_ATTACHED_TO_TOW_TRUCK, before the GET_IN.. trio) needs GET_"
}
```

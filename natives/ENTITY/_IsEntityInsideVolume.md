---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _IS_ENTITY_INSIDE_VOLUME

```c
// 0x935E617EC43B0E02
BOOL _IS_ENTITY_INSIDE_VOLUME(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0E170",
 "calls": 314,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, volume, mode): FUN_1415a98f0(id) checks class 0x2A72C62B = joaat(\"volBase\") (computed), takes the volume box (vfunc +0x60) and tests the entity position on all 3 axes after the same mode filter (FUN_141beebd0) as shipped _IS_ENTITY_INSIDE_SCRIPT_AREA (AEB4, just before); every id comes from shipped _TAG_GET_VOLUME (0x56681708); bracket _IS_ENTITY_INSIDE_SCRIPT_AREA.._IS_ENTITY_LAST_DAMAGE"
}
```

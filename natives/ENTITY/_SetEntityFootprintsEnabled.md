---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_FOOTPRINTS_ENABLED

```c
// 0xA0C567B69BADE54D
void _SET_ENTITY_FOOTPRINTS_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13A00",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_FOOTPRINTS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): FUN_143c27800 -> component FUN_144ff0ce0 -> [+0x10] byte +0x164 bit 7 = !BOOL (a disable bit); every caller sets 1 on peds right after _ADD_ENTITY_TRACKING_TRAILS / _CREATE_FOOTPATH_TRAIL; FO.. sorts between the address neighbours _SET_ENTITY_FADE_IN and _SET_ENTITY_FULLY_LOOTED, which the old TRACKING_TRAILS estimate does not"
}
```

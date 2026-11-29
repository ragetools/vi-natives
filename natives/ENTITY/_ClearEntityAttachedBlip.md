---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_ATTACHED_BLIP

```c
// 0x1EF22F2F686C14C4
void _CLEAR_ENTITY_ATTACHED_BLIP(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06100",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_ATTACHED_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> FUN_1440ce560(component 140a0aa60, 0): zeroes +0xb60 (via 141bffd90), the field 0xA91FFB6553372997 (SET_ENTITY_HEALTH..INVINCIBLE run, 143c271e0) sets to a blip handle (scripts pass the blip they also give BLIP_ADD_MODIFIER); setter/clear order matches 90AC/DA24; noun of the field guessed"
}
```

---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_CARRYING_FLAGS_FOR_ENTITY

```c
// 0x828B505A3C543043
void _SET_CARRYING_FLAGS_FOR_ENTITY(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C12AB0",
 "calls": 63,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_CARRYING_FLAGS_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, bitmask, BOOL): for each set bit 0..31 FUN_1430420e0(entity, bit, BOOL) sets/clears that bit of +0x864 of component 0x21 (created deferred if absent), the carriable component; scripts pass 1/0x1000/0x2000 on the player ped right beside _SET_ENTITY_CARRYING_FLAG(ped,0x40000000); bracket _SET_CARRIABLE_PICKUP_LIGHT..SET_DECISION_MAKER; noun is a guess"
}
```

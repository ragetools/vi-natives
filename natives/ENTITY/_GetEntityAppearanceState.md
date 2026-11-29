---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ENTITY_APPEARANCE_STATE

```c
// 0x191D55E268D66BAE
int _GET_ENTITY_APPEARANCE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C09A00",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_ENTITY_APPEARANCE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> hash: 143c30cd0 reads +0x4c of component 145162130, the field 0x03281C279D719709 (wave-3 _SET_ENTITY_APPEARANCE_STATE) stores; storyhubs read it and call that setter when it is 0; the getter pairing is solid but the name breaks order with the shipped _GET_ENTITY_ATTACHED_TO_PED_RIGHT_HAND just before it (only GET_ENTITY_ATTACHED_TO_[PED_S..Z].. fits there), so either th"
}
```

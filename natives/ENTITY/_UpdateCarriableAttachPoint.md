---
ns: ENTITY
confidence: rage.tools estimate low
---
## _UPDATE_CARRIABLE_ATTACH_POINT

```c
// 0x242E33FEE038FB77
void _UPDATE_CARRIABLE_ATTACH_POINT(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C17CE0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_UPDATE_CARRIABLE_ATTACH_POINT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, hash): FUN_141980e40 -> FUN_1440b7f00 stores the hash on component 0x21 (the carriable component, created deferred if missing); literals 0x831E3BE5 \"human_duffle_back\", 0xE4B1CF68 \"human_right_hand\", 0xC9843C43; the address run _UNREGISTER_ENTITY_EVENT_HANDLER..SET_PARTICLE_FX_LOOPED_ALPHA (sorts as UPDATE_PARTICLE_FX_LOOPED_ALPHA) forces UN[R-Z]/UPDATE_[A-P]"
}
```

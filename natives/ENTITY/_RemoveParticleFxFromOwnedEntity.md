---
ns: ENTITY
aliases: ["_REMOVE_OWNERSHIP_OF_ENTITY"]
confidence: rage.tools estimate low
---
## _REMOVE_PARTICLE_FX_FROM_OWNED_ENTITY

```c
// 0x8C2E59018695AB61
int _REMOVE_PARTICLE_FX_FROM_OWNED_ENTITY(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C11320",
 "calls": 18,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_REMOVE_PARTICLE_FX_FROM_OWNED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, flags, bool) -> 0: when flags != 0 edits the entity owner-pair records (helper shared with _SET_ENTITY_OWNER); scripts pass (vehicle, 2, 1) and (ped/weapon, 64, 1). Behaviour is ownership; the name only fits the ptfx sort window."
}
```

---
ns: PATHFIND
confidence: rage.tools estimate low
---
## _REMOVE_NAVMESH_BLOCKING_ENTITY

```c
// 0x4C62EA295794F116
void _REMOVE_NAVMESH_BLOCKING_ENTITY(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C112D0",
 "calls": 24,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PATHFIND::_REMOVE_NAVMESH_BLOCKING_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&guid) -> map-entity manager 140a54d90 vfunc +0xa0(mgr, 0x36, guid, 0, 1) then zeroes the guid; the guid comes from 0xF919(entity, 1, 1) at 3c04ad0 (ADD_MODEL..ADD_OWNED range); noun guessed; bracket REMOVE_MODEL_SWAP..REMOVE_PARTICLE_FX_IN_RANGE"
}
```

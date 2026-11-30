---
ns: OBJECT
aliases: ["_FORCE_OBJECT_SKELETON"]
confidence: rage.tools exe-ghidra-medium
---
## _FORCE_OBJECT_PHYSICS_INSTANCE

```c
// 0x0BEF5D03B6EBC651
BOOL _FORCE_OBJECT_PHYSICS_INSTANCE(Object p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C15FC0",
 "calls": 18,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves the object; if its physics instance (144e258a0, used by IS_ENTITY_IN_AIR/PLACE_ENTITY_ON_GROUND_PROPERLY) is absent, creates it via 1406e2d90(obj,0); returns whether it now exists. Scripts call it on pinned map entities before using them.",
 "estimate": "OBJECT::_FORCE_OBJECT_SKELETON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object (14133bbd0) -> 144e258a0 (fragment / skeleton instance); when absent 1406e2d90(obj,0) creates it; returns whether it exists now; callers then call GET_ENTITY_BONE_INDEX_BY_NAME / GET_WORLD_POSITION_OF_ENTITY_BONE on a pinned map entity; between FIX_OBJECT_FRAGMENT and ONLY_CLEAN_UP_OBJECT_WHEN_OUT_OF_RANGE"
}
```

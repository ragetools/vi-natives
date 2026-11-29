---
ns: OBJECT
confidence: rage.tools estimate low
---
## _RESET_OBJECT_PHYSICS_STATE

```c
// 0xD648B8B1C7FFB862
void _RESET_OBJECT_PHYSICS_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C18080",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_RESET_OBJECT_PHYSICS_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object) -> 144c18650: physics component (144e98ba0 +0xb0) 1438d7cd0(x, 0) rewrites its state byte +0x1c (sets bit 4 when bit 0 is set, clears bit 2), then clears bit 28 of object component 0xA +0x304; scripts call it on tagged props right before the deferred teleport 0x15BC (_SET_ENTITY_COORDS_AND_HEADING_NO_OFFSET_DEFERRED) and 0x2A16; meaning of the bits not shown"
}
```

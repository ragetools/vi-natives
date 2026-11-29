---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OBJECT_CAN_BREAK

```c
// 0x0FF370C83441E757
void _SET_OBJECT_CAN_BREAK(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17190",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_CAN_BREAK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, bool) -> 144c19d60: CObject (14133bbd0), object component slot 0xA (144dd11e0, type 4) +0x304 bit 31 = bool; same flag word as _SET_OBJECT_KICKABLE (bit 23 inverted); one call: (obj,0) after DETACH_ENTITY and before 0xE809 (phInst+0x1d4 float, old name _SET_OBJECT_BREAK_SCALE); what bit 31 means is not shown; sorts SET_OBJECT_ALLOW_LOW_LOD_BUOYANCY < it < 0x010C < SET_OBJE"
}
```

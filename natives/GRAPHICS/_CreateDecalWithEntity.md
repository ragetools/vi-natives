---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _CREATE_DECAL_WITH_ENTITY

```c
// 0xD0487A38CFFAC0C9
unsigned int _CREATE_DECAL_WITH_ENTITY(Vector3 p0, Vector3 p1, float p2, float p3, BOOL p4, float p5, float p6, float p7, BOOL p8, Entity p9, float p10, float p11, float p12, float p13);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:
* **p11**:
* **p12**:
* **p13**:

## Return value

## Research
```json
{
 "rva": "0x03C06940",
 "calls": 1,
 "arg_cells": 17,
 "return_cells": 1,
 "estimate": "GRAPHICS::_CREATE_DECAL_WITH_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Vector3 pos, Vector3 dir, w, h, BOOL, f, f, f, BOOL, entity, f, f, f, f) -> handle: 143c35b10 fills a 0x84-byte request (vtable 0x14637adc8, entity via 140350170) into a 32-entry pool (1435a16d0, 0x1492aefa8); one call with a ground position (GET_GROUND_Z_AND_NORMAL_FOR_3D_COORD), 50x50 and 1000.0; model estimate CREATE_DECAL kept, unverified"
}
```

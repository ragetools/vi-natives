---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _CREATE_DECAL_WITH_ENTITY

```c
// 0xD0487A38CFFAC0C9
Hash _CREATE_DECAL_WITH_ENTITY(Vector3 p0, Vector3 p1, float p2, float p3, BOOL p4, float p5, float p6, float p7, BOOL p8, Entity p9, float p10, float p11, float p12, float p13);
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
 "estimate_evidence": "fills a 0x84-byte request (vtable 14637adc8, entity via ResolveEntityRef) into a 32-entry pool (1435a16d0) and returns its index; script passes ground position and normal, 50x50 size, 1000.0"
}
```

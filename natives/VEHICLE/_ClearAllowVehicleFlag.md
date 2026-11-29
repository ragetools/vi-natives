---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CLEAR_ALLOW_VEHICLE_FLAG

```c
// 0xC94FBBCAD4B9A1F2
void _CLEAR_ALLOW_VEHICLE_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7F8C0",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_CLEAR_ALLOW_VEHICLE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bit) clears bit N of word +4 of component 141755d40 and mirrors it at +0x302c/+0xe88 of 141155000 (+0x3078 any-set flag); setter twin 0x9329D1192BF3BB2D sits between SET_ALLOW_VEHICLE_EXPLODES_ON_CONTACT and SET_AMBIENT_..., the +8-word pair is 0xBFF4BED033D87F63 / 0xAA47986C76046EAA, hence the ALLOW word; scripts pass 0,1,2,6"
}
```

---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_TAKE_PART_DAMAGE

```c
// 0x763A381E2860FF6B
void _SET_VEHICLE_CAN_TAKE_PART_DAMAGE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x02B792C0",
 "calls": 108,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_TAKE_PART_DAMAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bit 2 of byte +0x2b0 of component 0x15 (FUN_145049640) = !toggle; 4206 (bit 1) and 5F3B (bit 0) are called with it in triples; the only anchors in block 0x2b78-0x2b79 are SET_VEHICLE_NEEDS_TO_BE_HOTWIRED (model, medium) and _SET_VEHICLE_PART_PARAMETER, too weak to bound it; what the bit gates is not found"
}
```

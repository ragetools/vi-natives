---
ns: VEHICLE
aliases: ["_SET_VEHICLE_CAN_TAKE_PART_DAMAGE"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_PART_CAN_BE_DAMAGED

```c
// 0x763A381E2860FF6B
void _SET_VEHICLE_PART_CAN_BE_DAMAGED(Vehicle p0, BOOL p1);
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
 "estimate": "VEHICLE::_SET_VEHICLE_PART_CAN_BE_DAMAGED",
 "estimate_confidence": "low",
 "estimate_evidence": "damage component byte +0x2b0 bit 2 = !toggle, read back by 0x7E41; scripts pass false with entity proofs or once damage (0xC26C) >0.8, true when enabling vehicle damage"
}
```

---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CAN_BOAT_DEPLOY_ANCHOR

```c
// 0x0BE9ACFC940DE496
BOOL _CAN_BOAT_DEPLOY_ANCHOR(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7F4D0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_CAN_BOAT_DEPLOY_ANCHOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: 140bb45a0 (model flags +0x419 & 0xc0), not 140d230b0, driver flags +0x16 & 0x204 / +0x19 bit 3 clear, vfunc +0x288, then a model lookup of hash 0x6bdefb0c (14006e840) that must succeed; after CAN_ANCHOR_BOAT_HERE; meaning guessed"
}
```

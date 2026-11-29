---
ns: PED
confidence: rage.tools estimate low
---
## _DOES_PED_HAVE_ACTIVE_MOTION_FLAGS

```c
// 0xE986E78B94B9F40F
BOOL _DOES_PED_HAVE_ACTIVE_MOTION_FLAGS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF37D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_DOES_PED_HAVE_ACTIVE_MOTION_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: move-blend component FUN_144d9f7c0 +0x1EB0 -> +0x20 128-bit set (+0x30/+0x38) ANDed with a mask from FUN_1453a0550(&m,2,1,1), true if any bit set; run restarts after SET_VEHICLE_CONVERSATIONS_PERSIST, so D.. is allowed before ENABLE_STALL_WARNING_SOUNDS"
}
```

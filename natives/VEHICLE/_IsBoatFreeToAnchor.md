---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _IS_BOAT_FREE_TO_ANCHOR

```c
// 0x4F69C0F97CCD0A35
BOOL _IS_BOAT_FREE_TO_ANCHOR(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88A00",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "boat components (shared with IS_BOAT_ANCHORED/SET_BOAT_ANCHOR) 144dd0a10 +0x118 or 144f80af0 +0x7e8 bit 7; scripts call SET_BOAT_ANCHOR when true and keep slowing while false",
 "estimate": "VEHICLE::_IS_BOAT_FREE_TO_ANCHOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> boat components 144dd09f0/14510e7b0, then 144dd0a10 +0x118 or 144f80af0 +0x7e8 bit 7; scripts call SET_BOAT_ANCHOR when true and keep slowing the boat while false; between IS_BOAT_ANCHORED and _IS_BOAT_GROUNDED"
}
```

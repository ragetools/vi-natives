---
ns: VEHICLE
confidence: rage.tools exe-ghidra
---
## _DOES_VEHICLE_HAVE_ANY_TAG

```c
// 0x1A15286F2D390FFA
BOOL _DOES_VEHICLE_HAVE_ANY_TAG(Vehicle p0, Any tags);
```

## Parameters
* **p0**:
* **tags**:

## Return value

## Research
```json
{
 "rva": "0x04A80E20",
 "calls": 328,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves the vehicle, takes the component shared with _DOES_VEHICLE_HAVE_ALL_TAGS and returns true on the first hash of the script array found in its tag set (+0x680); scripts pass {Hash(\"suv\")}, {Hash(\"van\")}; sits between _DOES_VEHICLE_HAVE_ALL_TAGS and ..._DOOR.",
 "estimate": "VEHICLE::_DOES_VEHICLE_HAVE_ANY_TAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash array) -> bool: FUN_14213d4d0 tests each hash in the set +0x680 of vehicle component FUN_144db6340; sits just before DOES_VEHICLE_HAVE_ROOF; no new evidence for what the set holds"
}
```

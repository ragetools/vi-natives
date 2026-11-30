---
ns: VEHICLE
aliases: ["GET_SUITABLE_VEHICLE_OF_MODEL"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_RANDOM_VEHICLE_OF_MODEL_IN_SPHERE

```c
// 0x0655B748BDA840CC
Vehicle _GET_RANDOM_VEHICLE_OF_MODEL_IN_SPHERE(float x, float y, float z, float radius, Any model);
```

## Parameters
* **x**:
* **y**:
* **z**:
* **radius**:
* **model**:

## Return value

## Research
```json
{
 "rva": "0x04A85AD0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "shares the vehicle search (144aad3a0) with GET_RANDOM_VEHICLE_*_IN_SPHERE and GET_CLOSEST_VEHICLE, resolves the 5th argument to a model index (returns none if invalid) and picks a random hit; called through a native.cs wrapper",
 "estimate": "VEHICLE::GET_SUITABLE_VEHICLE_OF_MODEL",
 "estimate_confidence": "low"
}
```

---
ns: VEHICLE
aliases: ["GET_SUITABLE_VEHICLE_IN_AREA"]
confidence: rage.tools exe-behaviour+list
---
## GET_RANDOM_VEHICLE_IN_SPHERE

```c
// 0x9BF5426069120B2A
Entity GET_RANDOM_VEHICLE_IN_SPHERE(Vector3 p0, float p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A85A50",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "144aad620 calls the same base 144aad680 with mode 0 (vehicle position via 144dc3790) and a zero ignored vehicle, as the GTA V command calls its base with NO_BUMPER_CHECK and 0; (centre, radius, model, flags) -> vehicle; sorts after the two bumper variants at lower rvas"
}
```

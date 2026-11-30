---
ns: VEHICLE
aliases: ["GET_NPC_IS_ACTIVE"]
confidence: rage.tools estimate low
---
## _GET_MODEL_LENGTH_CLASS

```c
// 0xE3E90628DBA65261
BOOL _GET_MODEL_LENGTH_CLASS(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445E3B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_MODEL_LENGTH_CLASS",
 "estimate_confidence": "low",
 "estimate_evidence": "(model)->0..3: model info lookup 1400bf810, only for model type 5 (vehicle) with vehicle type +0x1dc == 9, bbox max.z-min.z against two float thresholds gives 3/2/1; native.cs wraps it beside 0D47/16B2/CB82"
}
```

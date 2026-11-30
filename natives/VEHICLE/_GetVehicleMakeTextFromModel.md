---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MAKE_TEXT_FROM_MODEL

```c
// 0x9226881282A84EA0
Any _GET_VEHICLE_MAKE_TEXT_FROM_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86960",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MAKE_TEXT_FROM_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Model table DAT_14a922f30 -> make +0xb4 -> make record +0x20 handle via the text-block helper; gamemodes binds it into a UI field next to other vehicle make data."
}
```

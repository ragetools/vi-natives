---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MANUFACTURER_TEXTURE_FROM_MODEL

```c
// 0x925CCED065F1D275
Any _GET_VEHICLE_MANUFACTURER_TEXTURE_FROM_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86A70",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MANUFACTURER_TEXTURE_FROM_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Model table -> make record +0x28 (same field F579 reads from a vehicle); scripts build (make name text, x, this) beside _GET_VEHICLE_MAKE_NAME_HASH_FROM_MODEL. Must sort after F579, hence not ..._MAKE_TEXTURE_FROM_MODEL."
}
```

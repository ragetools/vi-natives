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
 "estimate_evidence": "confidence:low: (model key) -> 64-bit: model table DAT_14a922f30 +0xb4 make -> DAT_14a922f38 record +0x28; scripts build (make label, x, this) triples beside C25D; it must sort after F579 (the vehicle form) so it cannot reuse that stem"
}
```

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
 "estimate_evidence": "confidence:low: (model key) -> 64-bit: model table DAT_14a922f30 +0xb4 make hash -> make table DAT_14a922f38 record +0x20 (64-bit value); a UI binding field in 947D; the meaning of +0x20 (text or image key) is unknown"
}
```

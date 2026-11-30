---
ns: VEHICLE
aliases: ["GET_VEHICLE_MAKE_NAME_HASH_FROM_MODEL"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MARKET_CATEGORY_FROM_MODEL

```c
// 0x7279FD16F3057A70
Hash _GET_VEHICLE_MARKET_CATEGORY_FROM_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86AC0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MARKET_CATEGORY_FROM_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Model table DAT_14a922f30 info +0x18 hash returned; native.cs wrapper sits with the other model-info getters (8EA4 +0x1c, E88B +0x14). Meaning of the field is a guess."
}
```

---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MARKET_SEGMENT_FROM_MODEL

```c
// 0x8EA42ED715E314E3
Hash _GET_VEHICLE_MARKET_SEGMENT_FROM_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A86B20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MARKET_SEGMENT_FROM_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Model table info +0x1c hash; shared.cs switches on 5 values to localized labels, overridden to a fixed label when the model has the 'military' tag. Noun guessed."
}
```

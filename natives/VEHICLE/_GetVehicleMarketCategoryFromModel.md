---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MARKET_CATEGORY_FROM_MODEL

```c
// 0x8EA42ED715E314E3
unsigned int _GET_VEHICLE_MARKET_CATEGORY_FROM_MODEL(Any p0);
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
 "estimate": "VEHICLE::_GET_VEHICLE_MARKET_CATEGORY_FROM_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (model key) -> hash: model table DAT_14a922f30 info +0x1c via 140019da0; shared switches on 5 values to text labels (overridden when the model has tag 0xAD7B8C13) and joins it with E88B's value/10 into one label; \"category\" is a guess"
}
```

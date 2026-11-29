---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_NAMED_ITEM

```c
// 0xC6283BF84E39FF5B
BOOL _IS_VEHICLE_NAMED_ITEM(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A360",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_NAMED_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 144f60150: the entity has the component at descriptor slot +0x78, or its model (archetype+0x60) is in the vehicle model item table DAT_14a922f30 (1400c6700); scripts then read _GET_CURRENT_VEHICLE_ITEM (0xDE89) and item info; words guessed, must sort IS_VEHICLE_MODEL < x < 0x9C80"
}
```

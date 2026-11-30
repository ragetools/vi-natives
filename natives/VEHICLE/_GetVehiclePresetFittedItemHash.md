---
ns: VEHICLE
aliases: ["_GET_VEHICLE_PRESET_VALUE"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_PRESET_FITTED_ITEM_HASH

```c
// 0xB5F440FBEDEBC47E
int _GET_VEHICLE_PRESET_FITTED_ITEM_HASH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A870F0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_PRESET_FITTED_ITEM_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Item table DAT_14a922f18, walks its fitted list (141698260) and returns value of the first accepted entry; eight engine functions it reaches are shared only with GET_VEHICLE_PLATE_TYPE."
}
```

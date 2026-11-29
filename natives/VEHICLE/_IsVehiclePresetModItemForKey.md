---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_PRESET_MOD_ITEM_FOR_KEY

```c
// 0xD6AEBF3B054E328C
BOOL _IS_VEHICLE_PRESET_MOD_ITEM_FOR_KEY(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8A5A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_PRESET_MOD_ITEM_FOR_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit key, item key) -> item table DAT_14a922f28 (the chassis-slot table of 0x6926), item+0x19==1, record+0x10 -> +0x18 == key; kind 1 of the script check where 0x6849 is kind 2; must sort between 0x6849 and 0xE8C4"
}
```

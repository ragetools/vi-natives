---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_MOD_ITEM_FOR_CHASSIS_SLOT

```c
// 0x6926DC255AACE5BE
BOOL _IS_MOD_ITEM_FOR_CHASSIS_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A890D0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_MOD_ITEM_FOR_CHASSIS_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item key) -> item table DAT_14a922f28 (sorted by +0x20, base DAT_14ab83ec0), item+0x19==1, record+0x10 slot list (+0x34 count, +0x38 entries of 0x40) holds 0xD418625E = joaat(\"chassis\") (1455bd340); scripts loop the keys from 0x0681EF3CF8D7BDD6 and keep the first that passes; same table as 0xD6AEBF3B054E328C; sorts IS_LAW_ENFORCEMENT_VEHICLE..IS_PED_ARMED"
}
```

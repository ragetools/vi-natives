---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _IS_WEAPON_SELECTION_DISABLED_FOR_PED

```c
// 0x1DCC2C16FEAFF6BF
BOOL _IS_WEAPON_SELECTION_DISABLED_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8B730",
 "calls": 45,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped,weaponHash)->bool: ped comp 144eda820 +0x10 bit 25 (written by 144ab6100: 0x91C88489A4B3C205 sets it, 0xF3EC1BE581569450 clears it); then true unless 1405777f0 exempts the weapon (tag 0xe5 or lists at weapon mgr +0x30/+0x70); scripts call it with weapon 0 and then 0xF3EC(ped,0)"
}
```

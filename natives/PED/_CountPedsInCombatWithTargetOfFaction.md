---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _COUNT_PEDS_IN_COMBAT_WITH_TARGET_OF_FACTION

```c
// 0x70B3CB8CB7AB82B1
int _COUNT_PEDS_IN_COMBAT_WITH_TARGET_OF_FACTION(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCF930",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, faction hash, flags) -> int: same counter FUN_144ef66d0(DAT_14a9ec5b0+0x18, ped, flags) as COUNT_PEDS_IN_COMBAT_WITH_TARGET, flags | 0x200000 plus filter FUN_143ce9b00 keeping peds whose faction (component +0x9c -> +0x14 -> FUN_140019da0) equals the hash; scripts pass joaat(\"law\") 0x11CA4541 with the player ped; sorts before ..._WITHIN_RADIUS"
}
```

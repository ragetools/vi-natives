---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _REVIVE_DYING_PED

```c
// 0x645D354421E46E97
void _REVIVE_DYING_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5610",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> 144be3f60: if health state == 3 (144eb1320 via 144e23940) posts event 0xE4 on 144f3aef0 and 142b82c80(ped, 0) resets the injury level (+0xA8) of component 0x15, adding it if missing; scripts call it then _FAKE_SET_PED_LOCO_INJURED; RETASK_PERSISTENT_CHARACTER < x < REVIVE_INJURED_PED"
}
```

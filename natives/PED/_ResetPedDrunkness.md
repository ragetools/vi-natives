---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _RESET_PED_DRUNKNESS

```c
// 0x11F9F41C1A1C8E20
void _RESET_PED_DRUNKNESS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4D50",
 "calls": 42,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "ped -> FUN_145e8eec0 -> FUN_14143f130(ped, 0, 0), the writer _SET_PED_DRUNKNESS uses for channel 10; called next to _ANIMPOSTFX_STOP_STACKHASH_POSTFX and _SET_PED_DRUNKNESS"
}
```

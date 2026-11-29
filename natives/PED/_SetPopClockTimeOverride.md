---
ns: PED
confidence: rage.tools estimate low
---
## _SET_POP_CLOCK_TIME_OVERRIDE

```c
// 0x30C5016110C16335
void _SET_POP_CLOCK_TIME_OVERRIDE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDB220",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_POP_CLOCK_TIME_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hour,minute,second): FUN_144bdf840 validates h<24, m<60, s<60 (FUN_144ebb770) and FUN_143b6c6c0 sets a time override DAT_14926ac90 with flag DAT_14926aca0 = 1; FUN_144ebb550/FUN_144f61c10 return it instead of the clock (DAT_14ab5cdd0) when set; scripts pass (20,0,0) beside _SET_POP_CONTROL_SPHERE; bracket _SET_PLAYER_GREET_DISABLED_FOR_PED < x < 0xB9C4; consumer subsystem not iden"
}
```

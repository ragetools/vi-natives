---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _TRY_GET_COOLDOWN_EXPIRY_TIME

```c
// 0xF26BBB12D65832CF
BOOL _TRY_GET_COOLDOWN_EXPIRY_TIME(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A96770",
 "calls": 50,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(hash, &int) -> bool: FUN_144a993c0 looks the hash up in map DAT_14a922ed0/ed8 (entries key, int) and writes the stored time; scripts compare (value - GET_GAME_TIMER) with a duration and then call 0x558F3B7015323155(hash, timer+duration) (sorts SET_CARGO..SET_CURRENT, fits SET_COOLDOWN); same map as 0xF99B; after TRANSITION_SCENARIO_TO_CONDITIONAL_ANIM, first of the TRY_ run"
}
```

---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _DISABLE_PERSISTENT_CHARACTER

```c
// 0x06270AD55E098FD2
void _DISABLE_PERSISTENT_CHARACTER(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC96D0",
 "calls": 521,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "FUN_144fcd1c0(hash) is the perschar-by-hash table (shared with _GET_PERSCHAR_OUTFIT, _SET_PERSCHAR_OUTFIT, _RESET_PERSCHAR_SCHEDULE); FUN_141110fc0(pc,1) sets +0x188 and recurses into child perschars, despawning; scripts call it then _FORCE_DESPAWN_PERSCHAR on the same hash; enable twin 0x3329A2F9532FE6AC"
}
```

---
ns: MISC
confidence: rage.tools estimate low
---
## _UNBLOCK_SCRIPT_REQUEST

```c
// 0x5DE8427DFFAFF878
void _UNBLOCK_SCRIPT_REQUEST();
```

## Research
```json
{
 "rva": "0x03E92F30",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_UNBLOCK_SCRIPT_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): 141dc53d0(DAT_14a9ec928, slot 4, current thread, zero vector) adds a per-script request; 0xE682DACD (between RESET_SPAWN_BLOCKING_AREAS and RESET_WANTED_LEVEL_DIFFICULTY) removes slot 4 through 141dc5300; slot 1 is used by many one-argument ped natives; called while the screen is faded out, before SET_TIME_SCALE(5)"
}
```

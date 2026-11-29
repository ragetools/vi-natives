---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_TALKING

```c
// 0x15E6BC7F1F299128
BOOL _IS_PED_TALKING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1B30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_TALKING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_144be7040 task/speech checks (FUN_145268800, +0x650 slot 0x12); one call near STOP_CURRENT_PLAYING_SPEECH and IS_ANY_SPEECH_PLAYING; earlier estimate"
}
```

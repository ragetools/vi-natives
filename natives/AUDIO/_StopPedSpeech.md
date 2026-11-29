---
ns: AUDIO
aliases: ["DROP_AMBIENT_PROP"]
confidence: rage.tools estimate low
---
## _STOP_PED_SPEECH

```c
// 0x16949799D9A3FD3A
void _STOP_PED_SPEECH(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF3760",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_STOP_PED_SPEECH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): CPed resolver, ped audio component FUN_144dd7540 and FUN_1417a0020(comp+0x4d0, 4) sets flag 4; called on perschar peds next to _HIDE_PED_WEAPONS and before CLEAR_PED_TASKS; meaning unknown; packet bracket unordered (after SET_VEHICLE_CONVERSATIONS_PERSIST)",
 "scripthook_vi_guess": "DROP_AMBIENT_PROP",
 "scripthook_vi_confidence": "inferred-medium"
}
```

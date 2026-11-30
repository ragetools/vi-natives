---
ns: AUDIO
aliases: ["_SET_SPECIAL_STATE_FOR_THIS_SCRIPT"]
confidence: rage.tools estimate low
---
## _SET_PED_WALLA_OVERRIDE_FOR_THIS_SCRIPT

```c
// 0xE4DF10F9E84EFF56
void _SET_PED_WALLA_OVERRIDE_FOR_THIS_SCRIPT(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD89B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_PED_WALLA_OVERRIDE_FOR_THIS_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): 0x143cdcbf0 takes the calling script thread (+0x348 id) and stores flag/owner in globals 0x1492dcd74/70; reaches 0x1411e4d50 like SET_PED_WALLA_DENSITY; gangexecution calls it with 1 right before SET_PED_WALLA_DENSITY(1,1)."
}
```

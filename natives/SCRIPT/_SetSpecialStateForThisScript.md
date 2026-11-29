---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_SPECIAL_STATE_FOR_THIS_SCRIPT

```c
// 0xE4DF10F9E84EFF56
void _SET_SPECIAL_STATE_FOR_THIS_SCRIPT(BOOL p0);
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
 "estimate": "SCRIPT::_SET_SPECIAL_STATE_FOR_THIS_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): 0x143cdcbf0 takes the current thread (0x144f61e80/0x144f61f30, skipped when state +0x344 == 7) and 0x143c78e30 stores (bool, thread +0x348 id) in globals 0x1492dcd74/0x1492dcd70; one call before SET_PED_WALLA_DENSITY in a group setup; reader not traced; placeholder"
}
```

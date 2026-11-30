---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_ENVIRONMENT_MODIFIER_BLEND

```c
// 0xB95D6C052D41C9D1
void _SET_SCRIPTED_ENVIRONMENT_MODIFIER_BLEND(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91630",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPTED_ENVIRONMENT_MODIFIER_BLEND",
 "estimate_confidence": "low",
 "estimate_evidence": "On the environment singleton SET_SNOW also uses, takes the current script's active entry and applies the value to each listed modifier; scripts feed a 0..1 lerp by distance or fade-out each frame, next to SET_SNOW(value)."
}
```

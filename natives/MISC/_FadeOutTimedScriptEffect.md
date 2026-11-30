---
ns: MISC
aliases: ["SET_LIGHTNING_LEVEL"]
confidence: rage.tools estimate low
---
## _FADE_OUT_TIMED_SCRIPT_EFFECT

```c
// 0x2AD2076436266599
void _FADE_OUT_TIMED_SCRIPT_EFFECT(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E84090",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_FADE_OUT_TIMED_SCRIPT_EFFECT",
 "estimate_confidence": "low",
 "estimate_evidence": "Same globals as 8D8F (duration and remaining = seconds*1000) with target 0.0 instead of 1.0: the fade-out twin. Script wrapper passes ms*0.001. Faded system unknown."
}
```

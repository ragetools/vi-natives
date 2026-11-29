---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_SCRIPT_RENDER_SCALE_LIMIT

```c
// 0x263FB676CF507EBB
void _SET_SCRIPT_RENDER_SCALE_LIMIT(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A97C20",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_SCRIPT_RENDER_SCALE_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> stores the float in 0x146dc9b8c, which 143107360 takes as a min() when it computes the two scale factors 0x146ab4cd8/cdc each frame; one mission sets 0.75 and 0.8 at heavy scenes; what is scaled is a guess"
}
```

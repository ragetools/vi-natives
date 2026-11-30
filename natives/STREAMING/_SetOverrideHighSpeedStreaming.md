---
ns: STREAMING
confidence: rage.tools estimate low
---
## _SET_OVERRIDE_HIGH_SPEED_STREAMING

```c
// 0x03E1D92B25423A35
void _SET_OVERRIDE_HIGH_SPEED_STREAMING(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD7870",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_SET_OVERRIDE_HIGH_SPEED_STREAMING",
 "estimate_confidence": "low",
 "estimate_evidence": "stores the bool at 0x1492dfb70 and sets override byte 0x1492dfb71 read by 0x14510c590 in place of a computed streaming state; scripts call it beside SET_FAR_DRAW_VEHICLES(1) in vehicle chases."
}
```

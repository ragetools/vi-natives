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
 "estimate_evidence": "confidence:low: (bool): 0x143cdd7f0 stores the bool at 0x1492dfb70 and sets the override byte 0x1492dfb71; reader 0x14510c590 returns the override when set, else a state from the 0x2b95ea5e system (+0x132 bits 4/8) and the gameplay director (+0x288); 0x14006bbb0 turns it into a 1.0/0.0 factor; scripts toggle it with SET_FAR_DRAW_VEHICLES and 0x1E41 and reset it with 0x3DFFFD21CFF3EA1E (writes the "
}
```

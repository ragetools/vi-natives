---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MOVABLE_LIGHT_SLOT_TYPE

```c
// 0x97A19F4DC914609B
int _GET_MOVABLE_LIGHT_SLOT_TYPE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500370",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_MOVABLE_LIGHT_SLOT_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot) -> int: same slot record +0x2B8; gamemodes passes it to 0x1D77FD96640D7676 with 0xF4B208C4B724634B(slot) to compute the light value later scaled by 0x0C1B*0xB2CA"
}
```

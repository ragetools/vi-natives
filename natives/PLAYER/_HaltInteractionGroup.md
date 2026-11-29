---
ns: PLAYER
confidence: rage.tools estimate low
---
## _HALT_INTERACTION_GROUP

```c
// 0xEE180F2C60D99935
void _HALT_INTERACTION_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04502580",
 "calls": 2253,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_HALT_INTERACTION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group): sets bit 1 of +0x148 (FUN_145e53e50); counterpart of 0x2BE0; verb invented, held by GRANT < HALT < HAS order"
}
```

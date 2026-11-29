---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_SHOP_PURCHASE

```c
// 0x2976017DD7C00020
void _TELEMETRY_SHOP_PURCHASE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CB180",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SHOP_PURCHASE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Guid, int) -> 142632880: 14220f1a0(int) sets the shop session (DAT_149e24d98+0x128) field +0x84 and notifies 142636a70, then if the Guid is the current shop item clears it; two script sites, only when the int is non-zero; name guessed"
}
```

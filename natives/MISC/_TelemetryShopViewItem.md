---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_SHOP_VIEW_ITEM

```c
// 0x9904591EFCC89B2E
void _TELEMETRY_SHOP_VIEW_ITEM(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CB240",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SHOP_VIEW_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Guid, int64) -> 141ca75c0: 145ac0360 records it in the shop session (+0x128, 141d2a1d0), 145b52a10(Guid, 1) makes it the current item (DAT_1476bcae0/af0); scripts store the same Guid as their focused item; last telemetry handler before 0xCFA5"
}
```

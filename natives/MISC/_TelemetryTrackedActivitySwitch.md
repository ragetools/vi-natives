---
ns: MISC
aliases: ["_TELEMETRY_SHOP_VIEW_ITEM"]
confidence: rage.tools estimate low
---
## _TELEMETRY_TRACKED_ACTIVITY_SWITCH

```c
// 0x9904591EFCC89B2E
void _TELEMETRY_TRACKED_ACTIVITY_SWITCH(Entity p0, Any p1);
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
 "estimate": "MISC::_TELEMETRY_TRACKED_ACTIVITY_SWITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "1459b7200: 145ac0360 records it in the shop session, then stores the Guid as current item DAT_1476bcae0 (+id via 141d6d3b0), zero Guid clears; scripts store the same Guid as the viewed item"
}
```

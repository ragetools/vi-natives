---
ns: MISC
aliases: ["_TELEMETRY_SHOP_PURCHASE"]
confidence: rage.tools estimate low
---
## _TELEMETRY_TRACKED_ACTIVITY_SET_STATE

```c
// 0x2976017DD7C00020
void _TELEMETRY_TRACKED_ACTIVITY_SET_STATE(Entity p0, int p1);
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
 "estimate": "MISC::_TELEMETRY_TRACKED_ACTIVITY_SET_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "14220f1a0(value) sets the shop session field, then if the Guid equals the current shop item (145ea6690) clears/refreshes DAT_1476bcae0; scripts pass the thread Guid and a nonzero int"
}
```

---
ns: MISC
aliases: ["TELEMETRY_SHOP_SELL"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TELEMETRY_TRACKED_ACTIVITY_STOP

```c
// 0x807374B2B1D90EDE
void _TELEMETRY_TRACKED_ACTIVITY_STOP(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB1E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "145b492c0: when the guid equals the current one (+0x160) it clears the record and DAT_1476bcae0 and fires 0x3b8768d6 and 0xd3454402; shared.cs calls it when removing the current entry of its collectible/secret/puzzle/activity priority list | third blind reading agrees: _TELEMETRY_STOP_SCRIPT_ACTIVITY"
}
```

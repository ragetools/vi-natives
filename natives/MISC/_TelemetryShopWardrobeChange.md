---
ns: MISC
aliases: ["_TELEMETRY_SHOP_LOADOUT_CHANGE"]
confidence: rage.tools estimate low
---
## _TELEMETRY_SHOP_WARDROBE_CHANGE

```c
// 0xEF80ED90D5803629
void _TELEMETRY_SHOP_WARDROBE_CHANGE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CB120",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SHOP_WARDROBE_CHANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "(Guid) builds player metric with hash 0x350bcc77 (type 9, loadout) via 142635730, the sibling of 0xC6FD; scripts call it after wardrobe/outfit menu commits"
}
```

---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_SHOP_LOADOUT_CHANGE

```c
// 0xEF80ED90D5803629
void _TELEMETRY_SHOP_LOADOUT_CHANGE(Entity p0);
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
 "estimate": "MISC::_TELEMETRY_SHOP_LOADOUT_CHANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Guid) -> 142638e90(type 9 = joaat \"wardrobe\") -> 1426383b0 / metric \"LOADOUT_PLAYER\", like 0x07B8 (type 8) and 0xC6FD (type 7); scripts call it after wardrobe/outfit menu commits with p0->f_E0; sits between TELEMETRY_SHOP_EXIT and the shop item natives"
}
```

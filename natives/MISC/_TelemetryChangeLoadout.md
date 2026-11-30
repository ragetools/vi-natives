---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_CHANGE_LOADOUT

```c
// 0x07B8F9CD43E93C89
void _TELEMETRY_CHANGE_LOADOUT(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CA9F0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_CHANGE_LOADOUT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444d48a0 -> 142635730 metric 0xd6213fb8 walking the player's loadout (LOADOUT_PLAYER, type 8; 0xEF80 is type 9 wardrobe); scripts pass Guid.Empty after an equip call; modpapi types the 2-cell arg as Entity"
}
```

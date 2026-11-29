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
 "estimate_evidence": "confidence:low: (Guid) -> 142638e90(type 8) -> 1426383b0 walks the player's loadout and builds metric 142635730 whose name getter decrypts to \"LOADOUT_PLAYER\"; type table 0x146204040 (type 9 = joaat \"wardrobe\", used by 0xEF80; type 7 by 0xC6FD); scripts pass Guid.Empty after an equip call; first of the telemetry run (0x44ca9f0..0x44cb240)"
}
```

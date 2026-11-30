---
ns: PED
aliases: ["_RESET_DAMAGE_STATE_OF_PED"]
confidence: rage.tools estimate low
---
## _RESET_CURRENT_PED_STATE

```c
// 0xDFF0F2C237224174
void _RESET_CURRENT_PED_STATE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD60B0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_CURRENT_PED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves ped, gets its component via SharedBy29_SetBuddyState(ped id) and zeroes int +0x650; scripts call it on partner/perschar peds during cleanup; field meaning unread."
}
```

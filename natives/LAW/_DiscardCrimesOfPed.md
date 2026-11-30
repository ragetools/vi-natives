---
ns: LAW
confidence: rage.tools estimate low
---
## _DISCARD_CRIMES_OF_PED

```c
// 0x26C0FED09E467C98
void _DISCARD_CRIMES_OF_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E83C20",
 "calls": 92,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_DISCARD_CRIMES_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves ped, resets its law component (stamps game time, 0x141abea90), then calls 0x141abe910(manager, ped) for every manager in 0x14ab767f0; scripts call it right after CLEAR_PLAYER_WANTED_LEVEL and before _SET_CUSTOM_LAW_DISPATCH_RESPONSE"
}
```

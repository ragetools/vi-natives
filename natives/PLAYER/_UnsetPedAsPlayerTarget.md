---
ns: PLAYER
aliases: ["_UPDATE_PED_CARRY_STATE"]
confidence: rage.tools estimate low
---
## _UNSET_PED_AS_PLAYER_TARGET

```c
// 0xF707E2C0E9A5A84B
void _UNSET_PED_AS_PLAYER_TARGET(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450AAF0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNSET_PED_AS_PLAYER_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "(Ped) -> 14450d130: flags the ped's entry dirty, walks its attachments, and calls the local player's +0x10e0 target object (1440f8ff0, shared with _UNMARK_ENTITY_AS_PLAYER_TARGET); sniffer-dog script calls it on the dog ped"
}
```

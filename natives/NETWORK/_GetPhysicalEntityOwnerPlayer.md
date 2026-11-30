---
ns: NETWORK
confidence: rage.tools estimate low
---
## _GET_PHYSICAL_ENTITY_OWNER_PLAYER

```c
// 0x3DF2532E5ACD9A72
int _GET_PHYSICAL_ENTITY_OWNER_PLAYER(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0BFE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "NETWORK::_GET_PHYSICAL_ENTITY_OWNER_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: ignores its entity and always returns 0xFF (no player). The only caller compares it with PLAYER.GET_PLAYER_INDEX() as an ownership test after _GET_LAST_VEHICLE_PED_WAS_USING."
}
```

---
ns: NETWORK
aliases: ["REMOVE_OBJECT_HIGH_DETAIL_MODEL"]
confidence: rage.tools estimate low
---
## _REMOVE_LOCAL_PLAYER_FROM_NETWORK_SESSION

```c
// 0x9C50EA5369F459D8
void _REMOVE_LOCAL_PLAYER_FROM_NETWORK_SESSION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C162D0",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_REMOVE_LOCAL_PLAYER_FROM_NETWORK_SESSION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: stub: empty handler, 1 cell (callers pass GET_PLAYER_INDEX()) in a branch taken when 0xE77C20FCE7C8AA9F() is set; between REMOVE_ALL_STICKY_BOMBS_FROM_ENTITY and REMOVE_PICKUP; nothing in the code names it",
 "scripthook_vi_guess": "REMOVE_OBJECT_HIGH_DETAIL_MODEL",
 "scripthook_vi_confidence": "inferred-medium"
}
```

---
ns: NETWORK
aliases: ["_NETWORK_GET_PLAYER_OWNER_OF_NETWORK_ID"]
confidence: rage.tools estimate low
---
## _NETWORK_GET_ENTITY_OWNER

```c
// 0xBC36A7C1593F878B
int _NETWORK_GET_ENTITY_OWNER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C14AC0",
 "calls": 27,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "NETWORK::_NETWORK_GET_ENTITY_OWNER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: stub: entity argument ignored, returns 0xFF (the invalid player index); between NETWORK_GET_ENTITY_IS_NETWORKED and NETWORK_GET_LOCAL_HANDLE with prefix NETWORK_GET_; the meaning rests on the signature only"
}
```

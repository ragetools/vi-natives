---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_GAMER_HANDLE_TO_STRING

```c
// 0xE469432E8083F500
int _NETWORK_GAMER_HANDLE_TO_STRING(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C14A10",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "NETWORK::_NETWORK_GAMER_HANDLE_TO_STRING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (gamer handle*, char[64]* out) -> clears out to \"\" (14375dca0: 1418af1f0 + 1428bd160, 0x40 bytes) and imports the handle into a discarded local: a debug text conversion stripped in retail; called when NETWORK_GET_PLAYER_FROM_GAMER_HANDLE returns 255; GAMER sorts between CHECK_ACCESS_AND_ALERT_IF_FAIL and GET_ENTITY_IS_NETWORKED"
}
```

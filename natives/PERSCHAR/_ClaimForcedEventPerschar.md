---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _CLAIM_FORCED_EVENT_PERSCHAR

```c
// 0xE57D5A7C8314EA1C
void _CLAIM_FORCED_EVENT_PERSCHAR(int p0, Entity p1, BOOL p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x0445C610",
 "calls": 26,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PERSCHAR::_CLAIM_FORCED_EVENT_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "Queues a 0x18-byte command (perschar id, flags) into a map keyed by the hash in the CHANGE_PLAYER_PED module; scripts call it per event case for player_lucia and player_jason via _QUERY_PERSCHAR_INDEX_FROM_HASH."
}
```

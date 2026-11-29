---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_SCRIPT_REQUEST_FOR_ALL_PLAYERS

```c
// 0x7BAA80094083D246
void _UNREGISTER_SCRIPT_REQUEST_FOR_ALL_PLAYERS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FD630",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UNREGISTER_SCRIPT_REQUEST_FOR_ALL_PLAYERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot 0..7, hash): thunk_FUN_142851ac0 visits every player record (DAT_14a94b7a8+0x150, stride 0x170) and FUN_141171240 -> FUN_1419d0a70 erases the key (current thread id, hash) from that record's slot set +0x18+slot*16; per-player variant is 0xCCFB5B184D9361EA(player id, slot, hash); what the slots hold is unknown"
}
```

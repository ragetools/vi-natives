---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLOSE_PLAYER_GROUP

```c
// 0x6AF9F7BD3763C8DE
void _CLOSE_PLAYER_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD310",
 "calls": 49,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLOSE_PLAYER_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: player action group (FUN_140fe7230, class 0x6FB75677 = joaat CPlayerActionGroup) -> FUN_1436d9300 queues (group, command 0xBC9641FE, 1) at library +0x7430; scripts call it immediately before 0xD00BBC05BA38C563 frees the group; command hash not resolved"
}
```

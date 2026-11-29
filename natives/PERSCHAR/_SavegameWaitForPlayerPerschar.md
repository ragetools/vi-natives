---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SAVEGAME_WAIT_FOR_PLAYER_PERSCHAR

```c
// 0x6616897E9C93C20C
Any _SAVEGAME_WAIT_FOR_PLAYER_PERSCHAR(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04461E20",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_SAVEGAME_WAIT_FOR_PLAYER_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (timeout ms, cancellation token, caller line) -> Task: takes the character id from the player ped (DAT_14ab56e38 component +0x58) and calls the same core 14447f0e0 as 0xB776; gamemodes awaits it with 10000 ms"
}
```

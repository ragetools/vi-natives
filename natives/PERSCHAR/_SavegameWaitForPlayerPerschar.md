---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-medium
---
## _SAVEGAME_WAIT_FOR_PLAYER_PERSCHAR

```c
// 0x6616897E9C93C20C
Any _SAVEGAME_WAIT_FOR_PLAYER_PERSCHAR(int timeoutMs, Any cancellationToken, int callerLine);
```

## Parameters
* **timeoutMs**:
* **cancellationToken**:
* **callerLine**:

## Return value

## Research
```json
{
 "rva": "0x04461E20",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Same async waiter core as 0xB776 (queue at 149dd7bb8, timeout + game time) with the character id taken from the player ped (component +0x58); gamemodes awaits it with 10000 ms before iterating saved data",
 "estimate": "PERSCHAR::_SAVEGAME_WAIT_FOR_PLAYER_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (timeout ms, cancellation token, caller line) -> Task: takes the character id from the player ped (DAT_14ab56e38 component +0x58) and calls the same core 14447f0e0 as 0xB776; gamemodes awaits it with 10000 ms"
}
```

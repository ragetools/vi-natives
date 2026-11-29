---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHARACTER_DATA_STATE

```c
// 0xA55825FFCF7E16EF
Any _GET_PLAYER_CHARACTER_DATA_STATE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500D40",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CHARACTER_DATA_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&found) -> pointer: FUN_140930000 returns the 0x149E24FD8 object itself (else default 0x149E24E48); gamemodes copies 36 bytes from it beside GET_CLOCK_*"
}
```

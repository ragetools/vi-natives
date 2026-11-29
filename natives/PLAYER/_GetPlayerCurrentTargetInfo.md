---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CURRENT_TARGET_INFO

```c
// 0xB845C964C7984C2E
BOOL _GET_PLAYER_CURRENT_TARGET_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04500B50",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CURRENT_TARGET_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, &struct[8]) -> bool: FUN_144517360 is 0xC60B without the vehicle test: the same FUN_143532c70 target record copied out by FUN_142cef3a0; gamemodes reads byte offset 20 of the struct through 0xF77F6F37AB9B41BA to get a position"
}
```

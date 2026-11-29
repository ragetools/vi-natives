---
ns: PLAYER
confidence: rage.tools estimate low
---
## _NOTIFY_PLAYER_TELEPORTED

```c
// 0xC8CDC967C4EE1412
void _NOTIFY_PLAYER_TELEPORTED(Vector3 p0, BOOL p1, float p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x045040E0",
 "calls": 11,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PLAYER::_NOTIFY_PLAYER_TELEPORTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Vector3, bool, float, int): FUN_144514ec0 -> local player ped component 0x20013 (FUN_14040c570, get-or-create) -> FUN_1439aaf40 stores the position, a direction (camera forward when the bool is set, else from the float heading via sin/cos) and the int (>=2 -> -1) at +0x35BB0.. of its +0x2148 object with the frame count, and sets a flag; scripts call it right after SET_ENTITY_COORD"
}
```

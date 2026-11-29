---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UPDATE_PLAYER_ATTENTION_EVENT

```c
// 0x1347937AA833A71A
void _UPDATE_PLAYER_ATTENTION_EVENT(int p0, Vector3 p1, Entity p2, BOOL p3, int p4, float p5, Vector3 p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x0450AB60",
 "calls": 6,
 "arg_cells": 10,
 "return_cells": 0,
 "estimate": "PLAYER::_UPDATE_PLAYER_ATTENTION_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, vector, entity, bool, int, float, vector), 10 cells -> FUN_14450cf80: player record FUN_145e53950, target from the entity (FUN_140350170, its +0x70 position) or from coordinates, offset by the vector, then FUN_14361e970(..., 0xB013A) builds the same kind of event as 0xB4C04754C63F26C5 (wave3 low _UPDATE_PLAYER_ENTITY_EVENT), which sorts right after; robberboatchase, clubhe"
}
```

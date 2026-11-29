---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_IN_AREA

```c
// 0xB7A6FCE3C95BF442
void _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_IN_AREA(int p0, Vector3 p1, unsigned int p2, Any* p3, Any* p4, Vector3 p5, Entity p6, int p7, float p8);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:

## Research
```json
{
 "rva": "0x044FDD70",
 "calls": 261,
 "arg_cells": 12,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_IN_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, coord, presetHash, shape*, params*, coord, entity, int, float) -> FUN_14451b040 on the focus manager of 0x1F402CF6851761F3 with a class 0xC shape object; order conflict: it follows 0x1C4C (shipped _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET), and X_IN_AREA sorts before X; the shipped stem is itself out of order (after ADD_PROP_SET_FOR_VEHICLE and _CLEAR_PLAYER_INTERACTIVE_FOCUS),"
}
```

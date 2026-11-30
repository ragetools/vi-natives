---
ns: PLAYER
aliases: ["_ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_IN_AREA"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_AREA_AT_COORDS

```c
// 0xB7A6FCE3C95BF442
void _ADD_PLAYER_INTERACTIVE_FOCUS_AREA_AT_COORDS(int player, Vector3 coords, Hash preset, Any area, Any* params, Vector3 offset, Entity p6, int flags, float heading);
```

## Parameters
* **player**:
* **coords**:
* **preset**:
* **area**:
* **params**:
* **offset**:
* **p6**:
* **flags**:
* **heading**:

## Research
```json
{
 "rva": "0x044FDD70",
 "calls": 261,
 "arg_cells": 12,
 "return_cells": 0,
 "evidence": "FUN_14451b040 on the player focus manager (+0x10C0 +0x10) adds a focus whose shape object must be type 0xC; scripts pass volume coords, scale and rotation: an area form of _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_AT_COORDS",
 "estimate": "PLAYER::_ADD_PLAYER_INTERACTIVE_FOCUS_PRESET_IN_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, coord, presetHash, shape*, params*, coord, entity, int, float) -> FUN_14451b040 on the focus manager of 0x1F402CF6851761F3 with a class 0xC shape object; order conflict: it follows 0x1C4C (shipped _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET), and X_IN_AREA sorts before X; the shipped stem is itself out of order (after ADD_PROP_SET_FOR_VEHICLE and _CLEAR_PLAYER_INTERACTIVE_FOCUS),"
}
```

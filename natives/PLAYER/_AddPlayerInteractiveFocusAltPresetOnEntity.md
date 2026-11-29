---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_ALT_PRESET_ON_ENTITY

```c
// 0x53B7109E57A7520A
void _ADD_PLAYER_INTERACTIVE_FOCUS_ALT_PRESET_ON_ENTITY(int p0, Entity p1, unsigned int p2, Any* p3, Any* p4, BOOL p5, Vector3 p6, Entity p7, int p8, float p9, Vector3 p10);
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
* **p9**:
* **p10**:

## Research
```json
{
 "rva": "0x044FDEF0",
 "calls": 12,
 "arg_cells": 15,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_PLAYER_INTERACTIVE_FOCUS_ALT_PRESET_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 15 cells (player, entity, int, preset script object (type 0xC), delegates, vectors): FUN_14451ab20 -> FUN_14451ad00 like _ADD_PLAYER_INTERACTIVE_FOCUS_PRESET (0x1C4C, entity) but converts the preset with FUN_143622490 instead of FUN_145a60020, the same split as 0xB7A6 vs _..._PRESET_AT_COORDS; the other preset kind is not named"
}
```

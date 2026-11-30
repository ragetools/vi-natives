---
ns: PLAYER
aliases: ["_UPDATE_PLAYER_ENTITY_EVENT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _UPDATE_PLAYER_INTERACTIVE_FOCUS_PRESET

```c
// 0xB4C04754C63F26C5
void _UPDATE_PLAYER_INTERACTIVE_FOCUS_PRESET(Player player, Vector3 coords, Entity p2, Hash presetHash);
```

## Parameters
* **player**:
* **coords**:
* **p2**:
* **presetHash**:

## Research
```json
{
 "rva": "0x0450AC00",
 "calls": 52,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "Same focus object as 0x1347: finds preset by hash (default 0xb013a) and sets a target built from the entity or coords via 143622b90; scripts pass GET_PLAYER_INDEX, coords or a persistent-character ped. | adjudicated (new)"
}
```

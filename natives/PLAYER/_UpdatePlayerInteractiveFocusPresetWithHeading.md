---
ns: PLAYER
aliases: ["_UPDATE_PLAYER_ATTENTION_EVENT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _UPDATE_PLAYER_INTERACTIVE_FOCUS_PRESET_WITH_HEADING

```c
// 0x1347937AA833A71A
void _UPDATE_PLAYER_INTERACTIVE_FOCUS_PRESET_WITH_HEADING(Player player, Vector3 coords, Entity p2, BOOL lookAtEntity, Hash presetHash, float heading, Vector3 offset);
```

## Parameters
* **player**:
* **coords**:
* **p2**:
* **lookAtEntity**:
* **presetHash**:
* **heading**:
* **offset**:

## Research
```json
{
 "rva": "0x0450AB60",
 "calls": 6,
 "arg_cells": 10,
 "return_cells": 0,
 "evidence": "Local player's interactive-focus object (getter shared with ADD_PLAYER_INTERACTIVE_FOCUS_PRESET), finds preset by hash (default 0xb013a), sets target from entity(+offset/look-at) or coords and heading (|h|>pi keeps preset's). | adjudicated (new)"
}
```

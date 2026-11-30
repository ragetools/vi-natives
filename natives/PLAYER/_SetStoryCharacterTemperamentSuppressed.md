---
ns: PLAYER
aliases: ["_SET_SWITCH_CHARACTER_AVAILABLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_STORY_CHARACTER_TEMPERAMENT_SUPPRESSED

```c
// 0x7EC277E8679C958F
void _SET_STORY_CHARACTER_TEMPERAMENT_SUPPRESSED(Hash character, BOOL toggle);
```

## Parameters
* **character**:
* **toggle**:

## Research
```json
{
 "rva": "0x04508D00",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "same story-character record +0x14c = bool; scripts clear it for jason and lucia before partner-switch checks; layout puts it between TEMPERAMENT_STATE and _VALUE, noun is a guess | third blind reading agrees: _SET_STORY_CHARACTER_TEMPERAMENT_LOCKED"
}
```

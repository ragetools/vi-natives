---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_STORY_CHARACTER_TEMPERAMENT_CONDITION

```c
// 0x8E7E5529D775CC9F
int _GET_STORY_CHARACTER_TEMPERAMENT_CONDITION(Hash character);
```

## Parameters
* **character**:

## Return value

## Research
```json
{
 "rva": "0x04501FA0",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(character hash) -> int: story-character record (same lookup as _GET_STORY_CHARACTER_TEMPERAMENT_VALUE, which reads +0x144) field +0x148, 0 with no record; scripts pass jason/lucia and switch 1/2/3 to localized text. | third blind reading agrees: _GET_STORY_CHARACTER_CONDITION"
}
```

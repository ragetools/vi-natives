---
ns: PLAYER
aliases: ["_IS_IN_USE_PLAYER_CHARACTER"]
confidence: rage.tools estimate low
---
## _IS_IN_USE_STORY_CHARACTER

```c
// 0xBEBA30120A24985E
BOOL _IS_IN_USE_STORY_CHARACTER(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502DA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_IN_USE_STORY_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "finds the story character record by hash (lookup shared with _GET_STORY_CHARACTER_TEMPERAMENT_VALUE, GET_TIME_SINCE_LAST_DEATH) and returns byte +0x154; script asks it of the other protagonist (lucia/jason) and bails when true"
}
```

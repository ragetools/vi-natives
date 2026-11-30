---
ns: MISC
aliases: ["SET_FOCUS_INTERIOR_ROOM"]
confidence: rage.tools estimate low
---
## _SET_AMBIENT_STORY_STATE

```c
// 0x68679A54F36E038F
void _SET_AMBIENT_STORY_STATE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04462030",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_AMBIENT_STORY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Stores its three ints into globals 14856bd98/9c/a0 and nothing else; gamemodes.story000 mirrors the same three values into Global_1A60..68 after folding a list of items; meaning unknown, name only fits the window"
}
```

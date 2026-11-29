---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PLAYER_FACIAL_MOOD

```c
// 0x59791CA11BEAE9E6
void _SET_PLAYER_FACIAL_MOOD(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDB120",
 "calls": 163,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, hash, priority 0..6): FUN_144bdf8e0 maps the priority through DAT_1466e54b8 and calls FUN_140863610(component FUN_1450bcca0, hash, priority, owner thread +0x348, 1); new: the hash literals resolve through the text table to moods, 0xDD86AA56 \"moodscared\", 0xD4C40235 \"moodnormal\", 0x0B416790 \"moodsleeping\", 0xDE533BC6 \"moodpanic\", 0x8F43E955 \"MoodTired\", 0x2C823F84 \"moodhappy\"; mostly PLAYER_P"
}
```

---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_STATUS_OF_SCRIPTED_PED_AMBIENT_SPEECH

```c
// 0x9818AC1135F0161E
int _GET_STATUS_OF_SCRIPTED_PED_AMBIENT_SPEECH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4EA0",
 "calls": 547,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(speechId) -> int: thunk 144861d10 looks the id up in the hash map DAT_14aaf2f50 and maps its state +0x214 through table 14631fc84 (0..5); scripts call _PLAY_SOUND_FROM_SCRIPTED_PED_AMBIENT_SPEECH(id) when it returns 3; sorts after 169B"
}
```

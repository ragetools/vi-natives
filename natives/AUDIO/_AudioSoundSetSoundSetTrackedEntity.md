---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _AUDIO_SOUND_SET_SOUND_SET_TRACKED_ENTITY

```c
// 0x76135DBC8D4B5FD5
void _AUDIO_SOUND_SET_SOUND_SET_TRACKED_ENTITY(int sound, Entity p1);
```

## Parameters
* **sound**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF1C40",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Stores the entity handle at +0x74 of a sound-set sound slot and sets flags 0x0101 at +0x79 (follow entity); wrapper sits beside _AUDIO_SOUND_SET_SOUND_SET_ENTITY, which writes only the handle. | blind second reading: _AUDIO_SOUND_SET_SOUND_SET_TARGET_ENTITY"
}
```

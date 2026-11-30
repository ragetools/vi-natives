---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _CHANGE_AUDIO_OBJECT_STATE

```c
// 0xF5FA75CD1DB37E7D
BOOL _CHANGE_AUDIO_OBJECT_STATE(int p0, int audioHash, BOOL toggle);
```

## Parameters
* **p0**:
* **audioHash**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x04BF2760",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Resolves arg0 in metadata store 0 and arg1 as an audio game object of type 0x36, builds it through the audio manager and applies it with the bool; returns success; script reapplies it when its value changes. | third blind reading agrees: _CHANGE_AUDIO_OBJECT_STATE"
}
```

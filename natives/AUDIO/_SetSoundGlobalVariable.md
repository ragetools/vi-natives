---
ns: AUDIO
aliases: ["_SET_STATIC_AUDIO_VARIABLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SOUND_GLOBAL_VARIABLE

```c
// 0x449EEE1BC16C2223
void _SET_SOUND_GLOBAL_VARIABLE(Hash variableName, float value);
```

## Parameters
* **variableName**:
* **value**:

## Research
```json
{
 "rva": "0x04BF94E0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, float) -> same global variable table as 1D82 (145213d60, 14aa31a28/48), value read as float; clubvideo passes 0x2461767B with a lerped amount each frame and 0 at cleanup | third blind reading agrees: _SET_SOUND_GLOBAL_VARIABLE"
}
```

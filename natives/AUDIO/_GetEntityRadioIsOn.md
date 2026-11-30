---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _GET_ENTITY_RADIO_IS_ON

```c
// 0x2D6C7D8A73506B74
BOOL _GET_ENTITY_RADIO_IS_ON(Entity p0, BOOL ignorePlaying);
```

## Parameters
* **p0**:
* **ignorePlaying**:

## Return value

## Research
```json
{
 "rva": "0x04BF3FF0",
 "calls": 45,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Entity radio audio object (shared with _GET_ENTITY_RADIO_GENRE/STATION) byte +0x3D7; arg true returns the flag alone, false also needs vfunc +0x68; scripts turn the vehicle radio on when it returns 0 | blind second reading: _GET_ENTITY_RADIO_IS_ON"
}
```

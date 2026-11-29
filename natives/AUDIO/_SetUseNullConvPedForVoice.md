---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _SET_USE_NULL_CONV_PED_FOR_VOICE

```c
// 0xE356E82339B11C92
void _SET_USE_NULL_CONV_PED_FOR_VOICE(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF96F0",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144c02ad0 -> 142aa42d0: conversation (state <= 5) hash list +0x48 (count +0x50, capacity +0x52): adds the speaker hash, or with arg false removes it; scripts call it with true right before SET_ENTITY_FOR_NULL_CONV_PED(conv, same speaker, entity)"
}
```

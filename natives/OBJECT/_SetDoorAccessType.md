---
ns: OBJECT
aliases: ["_SET_DOOR_AUDIO_HASH"]
confidence: rage.tools estimate low
---
## _SET_DOOR_ACCESS_TYPE

```c
// 0x0D3F1ADC72DBF7CB
void _SET_DOOR_ACCESS_TYPE(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6CB0",
 "calls": 38,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_ACCESS_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "door id -> door record; hash (e.g. 0xC081E587) looked up in table 0x147c22938, index stored +0x105, which with +0x106 (0xC42E) computes bit 7 of the door state; scripts set it on _GET_DOOR_FROM_HASH doors. Noun guessed."
}
```

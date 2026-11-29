---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SPEECH_REMOVE_GROUP_REQUEST

```c
// 0x920E2B0799F57078
void _SPEECH_REMOVE_GROUP_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9960",
 "calls": 1216,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SPEECH_REMOVE_GROUP_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id): 141985950 removes the entry 0xA029C510F280295A added from the calling script's slot list +0x198; beside _PED_REMOVE_SPEECH_RELATIONSHIP; sorts after A029 and before START_TASK_ITEM_INTERACTION; noun unsettled with A029"
}
```

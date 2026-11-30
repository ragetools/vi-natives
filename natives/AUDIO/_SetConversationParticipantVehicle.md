---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _SET_CONVERSATION_PARTICIPANT_VEHICLE

```c
// 0x54476B887203F3CE
void _SET_CONVERSATION_PARTICIPANT_VEHICLE(int p0, int p1, Vehicle p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF8780",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(conversation id, speaker hash, vehicle): conversation (142aa6c00) list +0x38/+0x40 searched by speaker hash (141b118d0) -> stores the vehicle handle at entry+0x88; scripts pass speakers 'nate' / 'andrea' with a tagged vehicle; sorts _SET_CHARACTER_STAT_VALUE < x < _SET_CONVERSATION_SINGLE_LINE"
}
```

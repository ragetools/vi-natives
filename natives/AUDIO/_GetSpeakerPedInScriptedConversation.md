---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _GET_SPEAKER_PED_IN_SCRIPTED_CONVERSATION

```c
// 0x169B4BAFDAB4FDBE
Entity _GET_SPEAKER_PED_IN_SCRIPTED_CONVERSATION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF4D70",
 "calls": 219,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(conversationId, index) -> Ped: 144c07bd0 finds the conversation and 142a99130 returns the ped handle (+0x58) of participant slot index (stride 0xe0 at +0xa8, bounded by the count at +0x30); sorts after GET_SEAT_PED_IS_USING"
}
```

---
ns: PED
aliases: ["_HAS_AI_GROUP_SECTION_COMPLETED"]
confidence: rage.tools estimate low
---
## _IS_AI_GROUP_SECTION_COMPLETE

```c
// 0x5CA5CEF4405ADB37
BOOL _IS_AI_GROUP_SECTION_COMPLETE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF5210",
 "calls": 378,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_AI_GROUP_SECTION_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the 0x9E92 handle, section < 4 and < count +0x1E8, returns byte +0x27C of section[idx] (stride 0x290, cleared by 0xBD6E); scripts print the objective once it is true; sorts after _INTERRUPT_SCRIPTED_CONVERSATION, before IS_AMBIENT_SPEECH_PLAYING"
}
```

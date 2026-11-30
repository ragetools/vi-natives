---
ns: PED
aliases: ["_IS_AUDIO_GROUP_SLOT_ACTIVE"]
confidence: rage.tools estimate low
---
## _IS_EXECUTING_AI_GROUP_SECTION

```c
// 0x58F42912BE725C5A
BOOL _IS_EXECUTING_AI_GROUP_SECTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF5770",
 "calls": 144,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_EXECUTING_AI_GROUP_SECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Twin of 0x5CA5: resolves the 0x9E92 group handle, section < 4, returns byte +0x27E of section[idx] (stride 0x290, cleared by 0xBD6E); scripts redo a stage when it is false; order keeps it in IsEntityAudio..IsFrontend"
}
```

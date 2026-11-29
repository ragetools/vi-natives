---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_ANY_SPEECH_QUEUED_FOR_ENTITY

```c
// 0x473BB18D1D7C82E9
BOOL _IS_ANY_SPEECH_QUEUED_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0D710",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_ANY_SPEECH_QUEUED_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity) -> bool via 143c2ccf0 (Ghidra I/O error, retried); called on the entity of 0x50B831D1(0x9A0FE0E5) beside IS_SCRIPTED_CONVERSATION_PLAYING / GET_CURRENT_SCRIPTED_CONVERSATION_LINE and IS_PED_RUNNING_MOBILE_PHONE_TASK; guessed"
}
```

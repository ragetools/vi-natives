---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_PED_AVAILABLE_FOR_CONVERSATION

```c
// 0xCDD971810F05C6DB
BOOL _IS_PED_AVAILABLE_FOR_CONVERSATION(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BFAAC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_PED_AVAILABLE_FOR_CONVERSATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 144bfadb0: CPed (14526e340), 140b436b0(ped,2), then false if any of engine tasks 0x93, 0x85, 0x24, 0x9a, 0x9e, 0x9f, 0x49 runs (145430e70(+0x9c, type)); the one call, on a perschar ped, sets state 21 with a timer when true; speech availability is a guess from the audio-lock block"
}
```

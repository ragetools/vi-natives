---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_ANY_SCRIPTED_CONVERSATION_PAUSED

```c
// 0xA284EF8E7B88B751
BOOL _IS_ANY_SCRIPTED_CONVERSATION_PAUSED(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF5400",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_ANY_SCRIPTED_CONVERSATION_PAUSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool thisScript) -> bool: FUN_142aa6e40 over the conversation list (+0xA58, count +0xB78): any with state +0x19C == 7, or state < 6 with flag 0x20 at +0x218, optionally owned (+0x1C4) by the current thread; sorts between _IS_ANY_SCRIPTED_CONVERSATION_ONGOING and _PLAYING; 'paused' is unverified"
}
```

---
ns: AUDIO
confidence: rage.tools estimate low
---
## _GET_SCRIPTED_CONVERSATION_IS_NEAR_END

```c
// 0x26235DCA888C4321
BOOL _GET_SCRIPTED_CONVERSATION_IS_NEAR_END(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4B10",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_GET_SCRIPTED_CONVERSATION_IS_NEAR_END",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (conv id) -> bool: state +0x19C > 2 and (lines +0x28 - current +0x56) of the line list <= threshold +0x1E4; scripts set a once-flag when it turns true; bracket GET_CURRENT_SCRIPTED_CONVERSATION_LINE < x < 0x51CE < _GET_SCRIPTED_CONVERSATION_NUM_LINES"
}
```

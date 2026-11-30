---
ns: PLAYER
confidence: rage.tools estimate low
---
## _WAS_PLAYER_SPEAKING

```c
// 0x0550D1281090D5CA
int _WAS_PLAYER_SPEAKING(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A971F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_WAS_PLAYER_SPEAKING",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: handler writes 0 and ignores the argument. Only caller tests it with _IS_SWITCH_PARTNER_ACTIVE and IS_ANY_SPEECH_PLAYING before partner dialogue. Name from context and window only."
}
```

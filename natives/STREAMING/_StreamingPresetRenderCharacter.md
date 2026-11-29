---
ns: STREAMING
confidence: rage.tools estimate low
---
## _STREAMING_PRESET_RENDER_CHARACTER

```c
// 0x07F7AC553636FE1F
BOOL _STREAMING_PRESET_RENDER_CHARACTER(int p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C176F0",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "STREAMING::_STREAMING_PRESET_RENDER_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character name hash, entity, BOOL) -> 143c224b0: entity -> pool id, 14261d720 (manager DAT_14875b5a0, callback 14261d330) returns BOOL; called only after 0x50A8 and 0xD63B succeed, with _GET_PERSCHAR_NAME(char) and the character's entity"
}
```

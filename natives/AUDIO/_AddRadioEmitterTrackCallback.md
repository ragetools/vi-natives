---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_RADIO_EMITTER_TRACK_CALLBACK

```c
// 0x162F83ECA6218A46
int _ADD_RADIO_EMITTER_TRACK_CALLBACK(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF0C80",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_ADD_RADIO_EMITTER_TRACK_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "as 0x11D6 with callback type 3 (FUN_145e90170 -> FUN_141c2efb0); scripts store the returned handle and register it on a prop entity together with 0x0EBE and 0x0918"
}
```

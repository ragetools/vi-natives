---
ns: STREAMING
confidence: rage.tools estimate low
---
## _STREAMING_PRESET_REQUEST

```c
// 0x50A8836310CB8585
BOOL _STREAMING_PRESET_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C17760",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "STREAMING::_STREAMING_PRESET_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (preset hash) -> 14261cec0(DAT_14875b5a0, hash): true when it is the current preset (+0x58); else, when the state +0x568 is 0 and the hash is in the map, starts it; scripts call it with \"preset_onthefly_render_characters\" and then poll 0xD63B"
}
```

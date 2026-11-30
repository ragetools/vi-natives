---
ns: AUDIO
confidence: rage.tools estimate low
---
## _PUSH_PLAYER_RADIO_OVERRIDE

```c
// 0x9204CFC4E4C4BC4B
BOOL _PUSH_PLAYER_RADIO_OVERRIDE(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF74B0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_PUSH_PLAYER_RADIO_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "local player's radio emitter (140643e00 on radio table +4000) -> 1414e4fc0(emitter, settings); scripts pass the radio settings struct next to SET_AUDIO_FLAG(4, ...)"
}
```

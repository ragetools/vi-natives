---
ns: AUDIO
confidence: rage.tools estimate low
---
## _AUDIO_GET_ID_FROM_INDEX

```c
// 0xECAB6CD21D966CC2
unsigned int _AUDIO_GET_ID_FROM_INDEX(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7F180",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_AUDIO_GET_ID_FROM_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> int: 1424ef650 resolves three values from the int, 1432e8450 turns them into the result; scripts store it and test != 0; between 0x07F7 and BLIP_SIREN; nothing names the subsystem"
}
```

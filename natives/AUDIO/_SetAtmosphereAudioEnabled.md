---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_ATMOSPHERE_AUDIO_ENABLED

```c
// 0x803612909A30AB6B
void _SET_ATMOSPHERE_AUDIO_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF8490",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_ATMOSPHERE_AUDIO_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> byte DAT_14ab73228+0x3132; every call passes 0, next to a databinding bool write; meaning unknown, the name only sorts SET_AMBIENT_ZONE_STATE < x < SET_ATTRIBUTE_BASE_RANK"
}
```

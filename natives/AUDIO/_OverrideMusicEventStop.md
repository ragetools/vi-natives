---
ns: AUDIO
confidence: rage.tools estimate low
---
## _OVERRIDE_MUSIC_EVENT_STOP

```c
// 0x732F3E594FEF9A13
void _OVERRIDE_MUSIC_EVENT_STOP(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF6EE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_OVERRIDE_MUSIC_EVENT_STOP",
 "estimate_confidence": "low",
 "estimate_evidence": "same body as 0x002A59EE (144c05d90 music manager +0x130 lookup and apply); one call with 0x72370C52 at a cleanup; the two differ only in id, name only orders them"
}
```

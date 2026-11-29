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
 "estimate_evidence": "confidence:low: (entity,Delegate)->int: as 0x11D6 with callback type 3 (FUN_145e90170 -> FUN_141c2efb0); scripts register it on a _TAG_GET_PROP prop after _CHANGE_ENTITY_AUDIO_MIX_GROUP and with 0x0EBE; bracket 0x11D6 < x < 0x0EBE; the event word is a guess"
}
```

---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_RADIO_EMITTER_STOPPED_CALLBACK

```c
// 0x11D6D35159CBF789
int _ADD_RADIO_EMITTER_STOPPED_CALLBACK(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF0BB0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_ADD_RADIO_EMITTER_STOPPED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "checks the delegate in the script heap, resolves the entity and FUN_144c10510 -> FUN_141c2efb0(..,type 4,..) registers it on the entity's radio emitter in the radio manager; returns a handle; first of four entity callback registrars sorted before _ADD_SCRIPTED_MUSIC_CALLBACK"
}
```

---
ns: AUDIO
aliases: ["_PUSH_ENTITY_AUDIO_SETTINGS"]
confidence: rage.tools estimate low
---
## _PUSH_ENTITY_RADIO_OVERRIDE

```c
// 0x334FA1E99A0A0520
BOOL _PUSH_ENTITY_RADIO_OVERRIDE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF73E0",
 "calls": 168,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_PUSH_ENTITY_RADIO_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "copies the radio settings struct (f_8 = 8, station/genre hashes as audio objects) and applies it to the entity's emitter (14183b4c0/1414e4fc0); 168 calls on vehicles and props"
}
```

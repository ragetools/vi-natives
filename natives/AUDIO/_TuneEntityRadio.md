---
ns: AUDIO
confidence: rage.tools estimate low
---
## _TUNE_ENTITY_RADIO

```c
// 0x31B01D2DA84EFE7B
BOOL _TUNE_ENTITY_RADIO(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BFA5C0",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_TUNE_ENTITY_RADIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: entity via FUN_140350170, station from 1419770a0(&st,8,bool) (bool -> radio manager DAT_14ab5cdf8+0xf54, else default station), then 142432790(&ent,1,st,8,0,b) or emitter 14245c5b0(st,b); same family as 0xE762 just before; every call passes 0; between TRIGGER_MUSIC_EVENT_WITH_HASH and UNFREEZE_RADIO_STATION"
}
```

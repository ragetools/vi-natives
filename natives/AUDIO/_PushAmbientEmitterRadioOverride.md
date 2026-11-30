---
ns: AUDIO
confidence: rage.tools estimate low
---
## _PUSH_AMBIENT_EMITTER_RADIO_OVERRIDE

```c
// 0x0D4C773BA6E9C6E8
BOOL _PUSH_AMBIENT_EMITTER_RADIO_OVERRIDE(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF7320",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_PUSH_AMBIENT_EMITTER_RADIO_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "emitter hash resolved as a game object (140194450), radio settings struct (type_C21AE...: station/genre, bools) applied by 144c05810; scripts fill the struct then call it with an emitter hash"
}
```

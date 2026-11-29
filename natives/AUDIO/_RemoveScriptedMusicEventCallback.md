---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_SCRIPTED_MUSIC_EVENT_CALLBACK

```c
// 0x24CC9013A3AFB4F1
void _REMOVE_SCRIPTED_MUSIC_EVENT_CALLBACK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF8030",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(callback id) -> 144531900: DAT_14ab73228+0x2610 list -> 14199cd20 removes the entry by id; the ids come from 0xFDA0BC869A81E87B (hash, delegate), which adds to the same +0x2610 list (144531800); scripts guard id != -1 and zero it after; sorts after _REMOVE_RADIO_CALLBACK; 'music event' from FDA0's estimate"
}
```

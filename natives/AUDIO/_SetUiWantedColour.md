---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_UI_WANTED_COLOUR

```c
// 0x971B9E922E84EFBD
void _SET_UI_WANTED_COLOUR(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9650",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_UI_WANTED_COLOUR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> DAT_14ab73228+0x312c; scripts pass 'red' / 'white' / 'gray' from the incident state machine in shared; the name only sorts SET_TRANSPORT_CONFIG_FLAG < x < BCE5"
}
```

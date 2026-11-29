---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_SCRIPT_LAW_MUSIC_STATE

```c
// 0xA620727E5E485B16
void _SET_SCRIPT_LAW_MUSIC_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9380",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_SCRIPT_LAW_MUSIC_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> DAT_14ab73228+0x311c; scripts pass a state hash (0xC91FB79C/0x79809130/0xFFB36A49/0x72D7DE92) right after BCE5 in the wanted/incident state machine of shared; meaning guessed"
}
```

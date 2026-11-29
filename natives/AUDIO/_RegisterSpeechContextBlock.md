---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REGISTER_SPEECH_CONTEXT_BLOCK

```c
// 0xC76DC72F6AB0DF3F
void _REGISTER_SPEECH_CONTEXT_BLOCK(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF7C00",
 "calls": 133,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_REGISTER_SPEECH_CONTEXT_BLOCK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, durationMs, flags): 142f711b0 adds a hash entry with expiry, flags, player ped and position to table DAT_147efe968 (0x30-byte entries); 140ba2080 drops entries on expiry, on a ped change (flag 1), or when the player moves 5 m (flag 8) / 100 m (flag 4) away; typical (hash,16000,-13); no hash literal resolves and no reader outside the table manager was found, so the subsystem "
}
```

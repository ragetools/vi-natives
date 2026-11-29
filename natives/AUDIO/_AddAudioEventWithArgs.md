---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_AUDIO_EVENT_WITH_ARGS

```c
// 0xF03D6B0B7AB5351B
void _ADD_AUDIO_EVENT_WITH_ARGS(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF07D0",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_ADD_AUDIO_EVENT_WITH_ARGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash, object[]): FUN_144c109d0 walks a boxed script array (ints, floats, hashes, Rage.fwLocalisedStringScript) into a parameter list and passes it with both hashes to FUN_142f72ad0; the first argument is always 0x571BDCE9, the array holds blip ids or HashStrings; bracket 0xBC14 < x < _ADD_CONVERSATION_CALLBACK"
}
```

---
ns: AUDIO
aliases: ["_SET_WHISTLE_CONFIG_FOR_PED"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_AUDIO_VARIABLE_ON_ENTITY

```c
// 0x7439640C669C97E5
void _SET_AUDIO_VARIABLE_ON_ENTITY(Entity p0, Hash variable, float value);
```

## Parameters
* **p0**:
* **variable**:
* **value**:

## Research
```json
{
 "rva": "0x04BF86D0",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "entity vfunc +0x168 audio object -> slot +0xa2 in table 149eddf08: updates or appends (hash, value) in a 16-entry variable list; scripts set 0x790DA330 to 1.0/0 around a soundbank sound (modpapi: _SET_WHISTLE_CONFIG_FOR_PED, out of window)",
 "estimate": "AUDIO::_SET_AUDIO_VARIABLE_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, float): entity vfunc +0x168 audio -> 1406f8ac0 -> slot +0xa2 in table 0x149eddf08 (0x90 stride) -> 1406f8b30/1452ce320 sets a variable; no call in the corpus; sorts SET_AUDIO_FLAG < x < _SET_CHARACTER_STAT_VALUE"
}
```

---
ns: AUDIO
aliases: ["AUDIO_VOICE_SET_VARIABLE_INT"]
confidence: rage.tools exe-ghidra
---
## _AUDIO_SOUND_SET_SOUND_SET_VARIABLE_INT

```c
// 0xEDE015BFB4DBF0BE
void _AUDIO_SOUND_SET_SOUND_SET_VARIABLE_INT(int sound, int variableName, int value);
```

## Parameters
* **sound**:
* **variableName**:
* **value**:

## Research
```json
{
 "rva": "0x04BF1D10",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Finds or adds a (name, value) pair in the 8-slot variable table at +0x30 of a sound-set sound and stores the int; wrapper next to the _SET_VARIABLE_FLOAT one, layout between SET_VARIABLE_FLOAT and STOP.",
 "estimate": "AUDIO::AUDIO_VOICE_SET_VARIABLE_INT",
 "estimate_confidence": "low"
}
```

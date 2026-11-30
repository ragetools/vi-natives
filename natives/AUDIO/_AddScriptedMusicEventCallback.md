---
ns: AUDIO
confidence: rage.tools exe-ghidra-medium
---
## _ADD_SCRIPTED_MUSIC_EVENT_CALLBACK

```c
// 0xFDA0BC869A81E87B
int _ADD_SCRIPTED_MUSIC_EVENT_CALLBACK(Hash event, Any* callback);
```

## Parameters
* **event**:
* **callback**:

## Return value

## Research
```json
{
 "rva": "0x04BF0FF0",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_144c10120 checks the delegate, FUN_144c10210 resolves it and FUN_144531800(music manager, hash, delegate) returns a handle (-1 on failure); counterpart of _REMOVE_SCRIPTED_MUSIC_EVENT_CALLBACK, sorts right after _ADD_SCRIPTED_MUSIC_CALLBACK",
 "estimate": "AUDIO::_ADD_SCRIPTED_MUSIC_EVENT_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, System.Delegate) -> int: FUN_144c10120 checks the delegate in the script heap, FUN_144c10210 resolves it and FUN_144531800(DAT_14ab73228, hash, delegate) returns a handle (-1 on failure), the shape of _ADD_CONVERSATION_CALLBACK; scripts call it right after _TRIGGER_MUSIC_EVENT_WITH_HASH, so music rests on call sites; bracket ADD_PED_TO_CONVERSATION < x < _AUDIO_ASSET_CREATE"
}
```

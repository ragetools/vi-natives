---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _PLAY_AMBIENT_SPEECH_FROM_ENTITY_NATIVE

```c
// 0x752A35F2866CD4A8
BOOL _PLAY_AMBIENT_SPEECH_FROM_ENTITY_NATIVE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF2EB0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, params struct*) -> bool: CEntity resolver, builds the speech params and submits to the global positional speech manager DAT_14a9fbfa0 (FUN_144c0d480) with the entity handle, exactly as PLAY_AMBIENT_SPEECH_FROM_POSITION_NATIVE (next handler) does with a position; PLAY_PED_AMBIENT_SPEECH_NATIVE uses the ped's own speech component; ENTITY < POSITION in that run"
}
```

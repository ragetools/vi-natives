---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-medium
---
## _IS_AMBIENT_CHARACTER_SPAWNED

```c
// 0x388DC74CB5038D77
BOOL _IS_AMBIENT_CHARACTER_SPAWNED(Entity perschar);
```

## Parameters
* **perschar**:

## Return value

## Research
```json
{
 "rva": "0x04BCF3F0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "perschar handle -> true when its ped (+0x38) is live/ready (state > 0x15) or its pending record +0x40 is spawned; scripts remember it before _FORCE_DESPAWN_PERSCHAR and call 0x21705E64B07E152E (spawn) when false",
 "estimate": "PERSCHAR::_IS_AMBIENT_CHARACTER_SPAWNED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar handle -> true when its spawned object +0x38 (FUN_144fdec90 / FUN_14530afd0) or record +0x40 (FUN_1407e1770) is live; scripts call 0x21705E64B07E152E then _FORCE_SPAWN_PERSCHAR when false"
}
```

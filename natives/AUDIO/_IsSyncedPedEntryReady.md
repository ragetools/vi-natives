---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_SYNCED_PED_ENTRY_READY

```c
// 0x80B98DC511564F4E
BOOL _IS_SYNCED_PED_ENTRY_READY(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF6B30",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_SYNCED_PED_ENTRY_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c06280: ped component slot 0x42 (14074f4f0) list of 0x2c-byte entries keyed by hash (+0x4c/+0x50); entry found and all its asset lists ready (140d8a6f0); entries added by 0x8E9AFE80626AEE27(ped, hash, entity, ...) and removed by 134D; hashes 0x62F33665, 0xD82DFAC8"
}
```

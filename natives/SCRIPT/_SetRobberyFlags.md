---
ns: SCRIPT
aliases: ["_SET_MAP_DATA_FLAGS"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_ROBBERY_FLAGS

```c
// 0xABADDE9E489FCD2A
void _SET_ROBBERY_FLAGS(int site, Any* flags);
```

## Parameters
* **site**:
* **flags**:

## Research
```json
{
 "rva": "0x0446A360",
 "calls": 129,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "site by hash in robbery table DAT_14ab76980; each true bool of the script struct sets or clears a bit in site bytes +0x214..+0x222 (helper shared with _SET_ROBBERY_SITE_STATE); 129 calls pass one field true/false per toggle",
 "estimate": "ENTITY::_SET_MAP_DATA_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14446b330(hash, struct*): container table DAT_14ab76980 as E4F7, FUN_142dfe620 sets/clears bits +0x214..+0x222; sorts between SET_FOCUS_POS_AND_VEL and 6879; no new evidence"
}
```

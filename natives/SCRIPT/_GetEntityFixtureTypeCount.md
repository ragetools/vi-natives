---
ns: SCRIPT
aliases: ["_GET_BUSINESS_NUM_FIXTURES"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_ENTITY_FIXTURE_TYPE_COUNT

```c
// 0x6A1E5D2F30F2398B
int _GET_ENTITY_FIXTURE_TYPE_COUNT(Hash site, int kind);
```

## Parameters
* **site**:
* **kind**:

## Return value

## Research
```json
{
 "rva": "0x04468EC0",
 "calls": 43,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "14194df00: site binary-searched in DAT_14ab76980, then switch on kind 0..16 returns a u16 count field (+0x28..+0x138); scripts loop index < count calling 969E for each fixture",
 "estimate": "SCRIPT::_GET_BUSINESS_NUM_FIXTURES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14194df00: site by hash in DAT_14ab76980, then 14194df70 returns a u16 count per kind 0..16 (fields +0x28..+0x138); scripts loop index < count calling 969E"
}
```

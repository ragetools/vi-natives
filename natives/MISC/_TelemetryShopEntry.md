---
ns: MISC
aliases: ["TELEMETRY_SHOP_ENTRY"]
confidence: rage.tools exe-ghidra-medium
---
## _TELEMETRY_SHOP_ENTRY

```c
// 0x4A08B8D89855593D
void _TELEMETRY_SHOP_ENTRY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CAFC0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "1426332b0 stores the hash in DAT_1468becc0 and a 16-byte Guid in DAT_1476cf3bc; 0xD7E9 clears exactly these; called by mechanic/showroom contact scripts on open with a shop hash and Guid",
 "estimate": "MISC::TELEMETRY_SHOP_ENTRY",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: RDR2 name; (shopHash, Guid) -> 1426332b0 stores the hash in DAT_1468becc0 and the Guid in DAT_1476cf3bc; 0xD7E9 (TELEMETRY_SHOP_EXIT) clears exactly these; scripts pass a hash with a constant System.Guid; ENTRY < EXIT matches the handler order"
}
```

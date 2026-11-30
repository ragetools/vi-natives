---
ns: PED
aliases: ["CREATE_PED"]
confidence: rage.tools exe-ghidra-medium
---
## _CREATE_PED

```c
// 0x0565F19B487129C6
Any _CREATE_PED(Hash model, Vector3 coords, float heading, BOOL isNetwork, BOOL bScriptHostPed, BOOL p5, Any models, BOOL p7, float rotation, Any cancelToken, int typeHandle);
```

## Parameters
* **model**:
* **coords**:
* **heading**:
* **isNetwork**:
* **bScriptHostPed**:
* **p5**:
* **models**:
* **p7**:
* **rotation**:
* **cancelToken**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04BC9040",
 "calls": 1,
 "arg_cells": 12,
 "return_cells": 1,
 "evidence": "(model, pos, heading, b, b, b, ptr, b, rot, token, type) -> Task<Handle>: model info lookup, up to 16 hashes from the array, base create core FUN_14115af50 with flag 1; the plain model-hash creator, async in VI; sorts last of the CreatePed* run",
 "estimate": "PED::CREATE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "list-signature,confidence:low: (model, pos, heading, b, b, b, ptr, b, rot, delegate, line) -> Task: FUN_14115ab20 -> FUN_14115af50 (model info FUN_1401a3430, up to 16 hashes from the ptr array) with flag 1 -> FUN_14115b2f0; 0x2871 builds on this core; last of the five, and CREATE_PED sorts after every CREATE_PED_* name; GTA V name untaken; which of 0xCF90/0x0565 is the plain one is not settled"
}
```
